import streamlit as st
from auth_core import authenticate

def main():
    st.set_page_config(page_title="Login simple")
    if "auth" not in st.session_state:
        st.title("Acceso")
        with st.form("login"):
            u = st.text_input("Usuario")
            p = st.text_input("Contraseña", type="password")
            ok = st.form_submit_button("Entrar")
        if ok:
            user = authenticate(u, p)
            if user:
                st.session_state.auth = user
                st.rerun()
            else:
                st.error("Usuario o contraseña incorrectos")
    else:
        st.sidebar.write(f"Usuario: **{st.session_state.auth['username']}**")
        if st.sidebar.button("Cerrar sesión"):
            del st.session_state.auth
            st.rerun()
        st.header("Área privada")
        st.write("Contenido protegido sin BBDD.")

if __name__ == "__main__":
    main()

