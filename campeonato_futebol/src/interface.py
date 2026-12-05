import sys
import os
from datetime import date, datetime, timedelta, timezone

# Adiciona a diretoria raiz ao sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
from src.modelos import GestorCampeonato, Serie, Jogo
from src.gestor_dados import GestorDados
from src.dados_sub10 import SERIES, construir_campeonato, jornada_final

# Configuração da página
st.set_page_config(page_title="Troféu Distrital Coimbra Sub10", layout="wide")

# Inicialização do gestor de dados
gestor_dados = GestorDados()

def criar_campeonato_inicial():
    """Campeonato inicial do Sub10 (equipas, calendário, resultados e adiamentos): ver src/dados_sub10.py."""
    g = construir_campeonato()
    gestor_dados.guardar_dados(g)
    return g

def precisa_reinstalar(dados):
    """True se os dados não existem ou não têm as séries / jornadas previstas (A-C: 11, D: 13)."""
    if dados is None or not dados.series or set(dados.series) != set(SERIES):
        return True
    for nome_s, s in dados.series.items():
        jornadas = set(j.jornada for j in s.jogos)
        if max(jornadas, default=0) < jornada_final(nome_s):
            return True
    return False


LIMITE_ADIAMENTO = date(2027, 1, 15)   # data máxima permitida para jogos adiados
DIAS_ATE_AVISO = 2                     # aviso de resultado em falta X dias após a data do adiamento

def agora_lisboa():
    """Data/hora atuais no fuso de Lisboa (UTC como alternativa se não houver base de fusos)."""
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("Europe/Lisbon"))
    except Exception:
        return datetime.now(timezone.utc)

def nome_equipa(serie, num):
    eq = serie.equipas.get(num)
    return eq.nome if eq else f"Equipa {num}"

def fmt_data(d):
    return d.strftime("%d/%m/%Y") if d else "?"

def avisos_resultado_em_falta(campeonato, hoje):
    """Jogos adiados, ainda sem resultado, cuja data já passou há pelo menos DIAS_ATE_AVISO dias."""
    avisos = []
    for nome_serie, serie in campeonato.series.items():
        for jogo in serie.jogos:
            d = jogo.data_adiamento_date()
            if jogo.adiado and not jogo.realizado and d and hoje >= d + timedelta(days=DIAS_ATE_AVISO):
                avisos.append((nome_serie, serie, jogo, d))
    return avisos

def jornada_mais_recente(jogos, default=None):
    """Devolve a última jornada com pelo menos um jogo realizado.
    Se ainda não houver resultados, devolve a primeira jornada existente (ou `default`)."""
    realizadas = [j.jornada for j in jogos if j.realizado]
    if realizadas:
        return max(realizadas)
    todas = [j.jornada for j in jogos]
    return min(todas) if todas else default

def campeonato_desatualizado(dados):
    """True se os objetos guardados na sessão vêm de uma versão anterior das classes
    (acontece quando o código é atualizado com uma sessão aberta)."""
    if not isinstance(dados, GestorCampeonato):
        return True
    return any(not isinstance(j, Jogo) for s in dados.series.values() for j in s.jogos)

# Carregamento seguro na memória de sessão
if (
    "campeonato" not in st.session_state
    or campeonato_desatualizado(st.session_state.get("campeonato"))
    or precisa_reinstalar(st.session_state.get("campeonato"))
):
    dados = gestor_dados.carregar_dados()
    if precisa_reinstalar(dados):
        st.session_state["campeonato"] = criar_campeonato_inicial()
    else:
        st.session_state["campeonato"] = dados

campeonato = st.session_state["campeonato"]

st.title("⚽ Troféu Distrital Coimbra - Sub10")

# Sidebar - Painel de Acesso Admin com controlo de estado seguro
st.sidebar.header("⚙️ Definições & Acesso")

pass_correta = st.secrets.get("ADMIN_PASSWORD", "admin123")

if "e_admin" not in st.session_state:
    st.session_state["e_admin"] = False

if not st.session_state["e_admin"]:
    senha_admin = st.sidebar.text_input("Palavra-passe Admin", type="password", key="input_pass")
    if senha_admin == pass_correta:
        st.session_state["e_admin"] = True
        st.rerun()
    elif senha_admin:
        st.sidebar.error("Palavra-passe incorreta.")
    st.sidebar.info("Modo Visitante (Consulta de resultados)")
else:
    st.sidebar.success("Modo Admin Ativo")
    if st.sidebar.button("🔒 Sair do Modo Admin"):
        st.session_state["e_admin"] = False
        st.rerun()

e_admin = st.session_state["e_admin"]

# Avisos de gravação (só para o admin): configuração em falta ou gravação recusada pelo GitHub
if e_admin:
    if not (gestor_dados.token and gestor_dados.repo):
        st.warning("⚠️ GITHUB_TOKEN e/ou GITHUB_REPO não estão definidos nos Secrets desta app: os resultados NÃO ficam guardados.")
    if st.session_state.get("erro_gravacao"):
        st.error("❌ " + st.session_state["erro_gravacao"])

# Indicador discreto de data/hora (fuso de Lisboa)
agora = agora_lisboa()
HOJE = agora.date()
st.sidebar.divider()
st.sidebar.caption(f"🕒 {agora:%d/%m/%Y %H:%M} (hora de Lisboa)")

# Avisos de resultado em falta (jogos adiados cuja data passou há 2+ dias)
avisos_em_falta = avisos_resultado_em_falta(campeonato, HOJE)
ids_jogos_em_aviso = {id(a[2]) for a in avisos_em_falta}
if avisos_em_falta:
    linhas_aviso = "\n".join(
        f"- **{ns}** · Jornada {jg.jornada}: {nome_equipa(sr, jg.equipa_casa)} vs {nome_equipa(sr, jg.equipa_fora)} "
        f"(adiado para {fmt_data(dt)})"
        for ns, sr, jg, dt in avisos_em_falta
    )
    st.warning(f"⚠️ **Resultado em falta** — jogos adiados cuja data já passou:\n{linhas_aviso}")

# Separadores Principais
tab_fase1, tab_fase2 = st.tabs(["Primeira Fase", "Segunda Fase"])

# ==================== ABA 1: PRIMEIRA FASE ====================
with tab_fase1:
    st.header("Primeira Fase")
    
    series_nomes = list(campeonato.series.keys())
    serie_sel = st.selectbox("Selecionar Série", series_nomes)
    s_obj = campeonato.series[serie_sel]

    if e_admin:
        with st.expander("🛠️ ÁREA ADMIN: Gestão de Jogos & Guia de Equipas", expanded=False):
            col_a, col_b = st.columns([1, 1])
            with col_a:
                st.write(f"**Equipas da {serie_sel}:**")
                for num, eq in sorted(s_obj.equipas.items()):
                    st.text(f"Nº {num}: {eq.nome}")
            
            with col_b:
                tab_add, tab_edit = st.tabs(["➕ Adicionar Jogo", "✏️ Alterar / Eliminar Jogo"])
                
                with tab_add:
                    num_casa = st.number_input("Nº Equipa Casa", min_value=1, max_value=20, value=1, key="ncasa")
                    num_fora = st.number_input("Nº Equipa Fora", min_value=1, max_value=20, value=2, key="nfora")
                    jornada_in = st.number_input("Jornada", min_value=1, max_value=30, value=12, key="jornada_in")
                    
                    if st.button("Agendar Jogo"):
                        if num_casa in s_obj.equipas and num_fora in s_obj.equipas:
                            s_obj.adicionar_jogo(int(jornada_in), int(num_casa), int(num_fora))
                            gestor_dados.guardar_dados(campeonato)
                            st.success(f"Jogo da Jornada {jornada_in} agendado!")
                            st.rerun()
                        else:
                            st.error("Número de equipa inválido para esta série.")
                            
                with tab_edit:
                    if not s_obj.jogos:
                        st.info("Não existem jogos para editar nesta série.")
                    else:
                        opcoes_jogos = {
                            f"J{j.jornada}: {s_obj.equipas.get(j.equipa_casa, Jogo(0,0,0)).nome} vs {s_obj.equipas.get(j.equipa_fora, Jogo(0,0,0)).nome}": idx
                            for idx, j in enumerate(s_obj.jogos)
                        }
                        jogo_sel_label = st.selectbox("Escolher Jogo a Alterar", list(opcoes_jogos.keys()))
                        jogo_idx = opcoes_jogos[jogo_sel_label]
                        jogo_alvo = s_obj.jogos[jogo_idx]
                        
                        nova_jornada = st.number_input("Nova Jornada", min_value=1, max_value=30, value=int(jogo_alvo.jornada), key="edit_jornada")
                        
                        equipas_dict = {f"Nº {num}: {eq.nome}": num for num, eq in sorted(s_obj.equipas.items())}
                        labels_equipas = list(equipas_dict.keys())
                        
                        idx_c_default = list(s_obj.equipas.keys()).index(jogo_alvo.equipa_casa) if jogo_alvo.equipa_casa in s_obj.equipas else 0
                        idx_f_default = list(s_obj.equipas.keys()).index(jogo_alvo.equipa_fora) if jogo_alvo.equipa_fora in s_obj.equipas else 0
                        
                        nova_casa_label = st.selectbox("Nova Equipa Casa", labels_equipas, index=idx_c_default, key="edit_casa")
                        nova_fora_label = st.selectbox("Nova Equipa Fora", labels_equipas, index=idx_f_default, key="edit_fora")
                        
                        col_bt1, col_bt2 = st.columns([1, 1])
                        with col_bt1:
                            if st.button("Guardar Alterações do Jogo"):
                                jogo_alvo.jornada = int(nova_jornada)
                                jogo_alvo.equipa_casa = equipas_dict[nova_casa_label]
                                jogo_alvo.equipa_fora = equipas_dict[nova_fora_label]
                                gestor_dados.guardar_dados(campeonato)
                                st.success("Jogo alterado com sucesso!")
                                st.rerun()
                        with col_bt2:
                            if st.button("🗑️ Eliminar Jogo"):
                                s_obj.jogos.pop(jogo_idx)
                                gestor_dados.guardar_dados(campeonato)
                                st.success("Jogo eliminado!")
                                st.rerun()

    # Indicador de jogos em falta da série (inclui adiados e não realizados)
    jogos_em_falta_serie = s_obj.jogos_em_falta()
    n_adiados_serie = sum(1 for jf in jogos_em_falta_serie if jf.adiado)
    sufixo_adiados = f" (dos quais {n_adiados_serie} adiado{'s' if n_adiados_serie != 1 else ''})" if n_adiados_serie else ""
    with st.expander(f"⏳ Jogos em falta nesta série: {len(jogos_em_falta_serie)}{sufixo_adiados}", expanded=False):
        if not jogos_em_falta_serie:
            st.write("Não há jogos em falta.")
        for jf in jogos_em_falta_serie:
            if jf.adiado:
                marca = f" — adiado para {fmt_data(jf.data_adiamento_date())}"
            elif jf.nao_realizado:
                marca = " — não realizado"
            else:
                marca = ""
            st.write(f"- Jornada {jf.jornada}: {nome_equipa(s_obj, jf.equipa_casa)} vs {nome_equipa(s_obj, jf.equipa_fora)}{marca}")

    col1, col_espaco, col2 = st.columns([1.1, 0.15, 0.95])
    
    with col1:
        st.subheader("🗓️ Jogos & Resultados")
        
        jornadas_existentes = sorted(list(set(j.jornada for j in s_obj.jogos))) if s_obj.jogos else []
        
        if jornadas_existentes:
            col_f1, col_f2 = st.columns([1, 1])
            # Ao entrar (ou ao mudar de série) abre na jornada mais recente com jogos realizados
            chave_filtro = f"filtro_jornada_{serie_sel}"
            if st.session_state.get(chave_filtro) not in jornadas_existentes:
                st.session_state[chave_filtro] = jornada_mais_recente(s_obj.jogos)
            with col_f1:
                jornada_filtro = st.selectbox("Filtrar por Jornada", jornadas_existentes, key=chave_filtro)
        else:
            jornada_filtro = None

        jogos_exibir = [j for j in s_obj.jogos if j.jornada == jornada_filtro] if jornada_filtro else s_obj.jogos

        if not jogos_exibir:
            st.info("Nenhum jogo agendado.")
        else:
            for idx, jogo in enumerate(jogos_exibir):
                eq_c = s_obj.equipas.get(jogo.equipa_casa)
                eq_f = s_obj.equipas.get(jogo.equipa_fora)
                
                nome_c = eq_c.nome if eq_c else f"Equipa {jogo.equipa_casa}"
                nome_f = eq_f.nome if eq_f else f"Equipa {jogo.equipa_fora}"
                
                st.markdown(
                    f"""
                    <div style="
                        background-color: #1e293b;
                        color: #ffffff;
                        padding: 10px 14px;
                        border-radius: 8px;
                        border-left: 5px solid #00d47e;
                        margin-bottom: 8px;
                        font-size: 15px;
                        font-weight: 600;
                    ">
                        ⚽ Jornada {jogo.jornada}: {nome_c} <span style="color: #94a3b8; font-weight: 400;">vs</span> {nome_f}
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                if jogo.adiado:
                    res_texto = "Adiado"
                elif jogo.nao_realizado:
                    res_texto = "Não realizado"
                elif jogo.realizado:
                    res_texto = f"{jogo.golo_casa} - {jogo.golo_fora}"
                else:
                    res_texto = "Por jogar"
                data_adiada = jogo.data_adiamento_date()
                
                if e_admin:
                    col_r1, col_r2 = st.columns([1, 1])
                    with col_r1:
                        opcoes_res = ["Por jogar", "1 - 0", "0 - 0", "0 - 1", "Adiado", "Não realizado"]
                        idx_default = opcoes_res.index(res_texto) if res_texto in opcoes_res else 0
                        
                        novo_res = st.selectbox(
                            f"Resultado (Jogo {idx+1})",
                            opcoes_res,
                            index=idx_default,
                            key=f"res_{serie_sel}_{jogo.jornada}_{idx}"
                        )
                        
                        data_sel = None
                        if novo_res == "Adiado":
                            min_d = min(HOJE, data_adiada) if data_adiada else HOJE
                            max_d = max(LIMITE_ADIAMENTO, min_d)
                            data_sel = st.date_input(
                                "Data do jogo adiado",
                                value=min(data_adiada or HOJE, max_d),
                                min_value=min_d,
                                max_value=max_d,
                                format="DD/MM/YYYY",
                                key=f"data_{serie_sel}_{jogo.jornada}_{idx}"
                            )
                        elif novo_res == "Não realizado":
                            st.caption("Sem data de realização. Para ser acompanhado, escolher depois \"Adiado\" e uma data.")

                        if st.button(f"Guardar Resultado", key=f"btn_{serie_sel}_{jogo.jornada}_{idx}"):
                            if novo_res == "Por jogar":
                                jogo.repor_por_jogar()
                            elif novo_res == "Adiado":
                                jogo.adiar(data_sel.isoformat())
                            elif novo_res == "Não realizado":
                                jogo.marcar_nao_realizado()
                            else:
                                gc, gf = map(int, novo_res.split(" - "))
                                jogo.definir_resultado(gc, gf)
                            
                            gestor_dados.guardar_dados(campeonato)
                            st.success("Resultado guardado!")
                            st.rerun()
                else:
                    cor_status = "#00d47e" if jogo.realizado else "#94a3b8"
                    if jogo.adiado:
                        res_texto = f"Adiado para {fmt_data(data_adiada)}"
                        cor_status = "#f59e0b"
                    elif jogo.nao_realizado:
                        cor_status = "#f59e0b"
                    st.markdown(
                        f"""
                        <div style="margin-top: -2px; margin-bottom: 12px; padding-left: 4px; font-size: 14px;">
                            <span style="color: #94a3b8;">Resultado:</span> 
                            <strong style="color: {cor_status}; font-size: 15px;">{res_texto}</strong>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                # Estado de adiamento e aviso junto ao jogo
                if jogo.adiado and e_admin:
                    st.caption(f"📅 Adiado para {fmt_data(data_adiada)}")
                if id(jogo) in ids_jogos_em_aviso:
                    st.warning(f"⚠️ Resultado em falta — jogo adiado para {fmt_data(data_adiada)}.")
                st.divider()

    with col2:
        st.subheader("📊 Tabela de Classificação")
        df_classif = s_obj.obter_classificacao()
        if not df_classif.empty:
            st.dataframe(
                df_classif,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "Equipa": st.column_config.TextColumn("Equipa", width="medium"),
                    "Pts": st.column_config.NumberColumn("Pts", width="small"),
                    "J": st.column_config.NumberColumn("J", width="small"),
                    "V": st.column_config.NumberColumn("V", width="small"),
                    "E": st.column_config.NumberColumn("E", width="small"),
                    "D": st.column_config.NumberColumn("D", width="small"),
                }
            )
        else:
            st.info("Sem equipas registadas.")
