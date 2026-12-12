# Filtros de formato numérico en español (es-PY).
#
# El dashboard formatea con Intl.NumberFormat('es-PY'); las páginas en Markdown
# publicaban los enteros crudos. Estos filtros alinean ambas salidas:
#
#   {{ 15560 | numero }}                 -> 15.560
#   {{ 12.738 | decimal: 1 }}            -> 12,7
#
# Solo actúan sobre números; cualquier otro valor pasa sin cambios.

module FormatoEs
  # Entero con punto de miles. No toca strings que no sean números.
  def numero(input)
    return input if input.nil?

    s = input.to_s
    return s unless s.match?(/\A-?\d+\z/)

    negativo = s.start_with?("-")
    digitos = negativo ? s[1..] : s
    salida = digitos.reverse.scan(/\d{1,3}/).join(".").reverse
    negativo ? "-#{salida}" : salida
  end

  # Número con coma decimal. `decimales` por defecto: 1.
  def decimal(input, decimales = 1)
    return input if input.nil?

    entero, fraccion = Kernel.format("%.#{decimales.to_i}f", input.to_f).split(".")
    salida = numero(entero)
    fraccion ? "#{salida},#{fraccion}" : salida
  end
end

Liquid::Template.register_filter(FormatoEs)
