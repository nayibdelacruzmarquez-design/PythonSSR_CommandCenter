class UIValidator:
    @staticmethod
    def validate_numeric(texto_propuesto):
        """
        Garantiza que solo se ingresen números en el ID.
        Permite la cadena vacía para que el usuario pueda borrar y reescribir.
        """
        # Si el campo está vacío (porque borramos), permitimos el cambio
        if texto_propuesto == "":
            return True

        # Si contiene texto, solo permitimos si todos los caracteres son números
        return texto_propuesto.isdigit()