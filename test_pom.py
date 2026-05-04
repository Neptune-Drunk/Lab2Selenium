from login_page import LoginPage  # Importamos nuestra clase


def test_ejecucion_pom(driver):
    """Prueba POM: Login Fallido con usuario bloqueado"""
    driver.get("https://saucedemo.com")

    # Instanciamos la página
    login = LoginPage(driver)
    # Caso de Uso: Login Fallido
    login.ingresar_credenciales("locked_out_user", "secret_sauce")
    login.click_login()
    mensaje = login.obtener_error()
    assert "locked out" in mensaje
    print(f"Resultado de la prueba: {mensaje}")
