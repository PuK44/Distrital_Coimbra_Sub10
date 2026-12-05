import json
import os
import requests
import streamlit as st
from src.modelos import GestorCampeonato

class GestorDados:
    def __init__(self, ficheiro_local="dados_sub10.json"):
        self.ficheiro_local = ficheiro_local
        self.token = st.secrets.get("GITHUB_TOKEN", None)
        self.repo = st.secrets.get("GITHUB_REPO", None)
        self.branch = st.secrets.get("GITHUB_BRANCH", "main")
        self.caminho_github = "campeonato_futebol/dados_sub10.json"

    def carregar_dados(self) -> GestorCampeonato:
        # Tenta carregar primeiro a partir do GitHub via API se configurado
        if self.token and self.repo:
            url = f"https://raw.githubusercontent.com/{self.repo}/{self.branch}/{self.caminho_github}"
            headers = {"Authorization": f"token {self.token}"}
            try:
                res = requests.get(url, headers=headers)
                if res.status_code == 200:
                    dados = json.loads(res.text)
                    return GestorCampeonato.from_dict(dados)
            except Exception as e:
                st.warning(f"Aviso: Não foi possível carregar do GitHub ({e}). Tentando ficheiro local.")

        # Fallback para ficheiro local
        if os.path.exists(self.ficheiro_local):
            try:
                with open(self.ficheiro_local, "r", encoding="utf-8") as f:
                    dados = json.load(f)
                    return GestorCampeonato.from_dict(dados)
            except Exception:
                pass

        return None

    def guardar_dados(self, gestor: GestorCampeonato):
        dados_dict = gestor.to_dict()
        conteudo_json = json.dumps(dados_dict, indent=4, ensure_ascii=False)

        # 1. Guarda localmente
        with open(self.ficheiro_local, "w", encoding="utf-8") as f:
            f.write(conteudo_json)

        # 2. Faz o commit automático no GitHub via API
        st.session_state["erro_gravacao"] = None
        if not (self.token and self.repo):
            st.session_state["erro_gravacao"] = (
                "Os Secrets GITHUB_TOKEN e/ou GITHUB_REPO não estão definidos nesta app: "
                "o resultado só ficou guardado temporariamente e perde-se quando a app reiniciar."
            )
        if self.token and self.repo:
            url_api = f"https://api.github.com/repos/{self.repo}/contents/{self.caminho_github}"
            headers = {
                "Authorization": f"token {self.token}",
                "Accept": "application/vnd.github.v3+json"
            }

            try:
                # Obter o SHA do ficheiro atual para poder atualizar
                get_res = requests.get(url_api, headers=headers, params={"ref": self.branch})
                sha = get_res.json().get("sha") if get_res.status_code == 200 else None

                import base64
                conteudo_b64 = base64.b64encode(conteudo_json.encode("utf-8")).decode("utf-8")

                payload = {
                    "message": "Update dados_sub10.json via Streamlit App",
                    "content": conteudo_b64,
                    "branch": self.branch
                }
                if sha:
                    payload["sha"] = sha

                res = requests.put(url_api, headers=headers, json=payload, timeout=30)
                if res.status_code not in (200, 201):
                    try:
                        detalhe = res.json().get("message", "")
                    except Exception:
                        detalhe = res.text[:200]
                    dicas = {
                        401: "token inválido ou expirado",
                        403: "o token não tem permissão de escrita (Contents: Read and write) neste repositório",
                        404: "repositório não encontrado ou o token não tem acesso a ele (confirma GITHUB_REPO e o acesso do token)",
                        409: "conflito ao atualizar o ficheiro; tenta de novo",
                        422: "pedido recusado pelo GitHub (confirma GITHUB_BRANCH)",
                    }
                    dica = dicas.get(res.status_code, "")
                    st.session_state["erro_gravacao"] = (
                        f"O GitHub recusou a gravação (código {res.status_code}"
                        f"{': ' + dica if dica else ''}). Resposta: {detalhe}. "
                        "O resultado só ficou guardado temporariamente."
                    )
            except Exception as e:
                st.session_state["erro_gravacao"] = f"Erro ao guardar no GitHub: {e}"
                st.error(f"Erro ao guardar no GitHub: {e}")