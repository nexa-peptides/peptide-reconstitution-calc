# Español

Aritmética de reconstitución de péptidos liofilizados para investigación, en Python y JavaScript, con **312 casos de referencia** para comprobar cualquier otra calculadora, hoja de cálculo o aplicación.

La calculadora en línea, en español, usa la misma aritmética: **[nexa-peptides.com/calculadora](https://nexa-peptides.com/calculadora/)**.

!!! warning "Solo para uso en investigación"
    Este proyecto es aritmética de laboratorio: conversión de unidades y concentración. No calcula dosis ni ofrece indicaciones de administración, preparación o uso clínico.

## Qué calcula

Con el contenido del vial (mg), el volumen de diluyente (mL) y una cantidad objetivo (mg o mcg):

| Resultado | Fórmula |
|---|---|
| Concentración (mg/mL) | contenido del vial ÷ volumen de diluyente |
| Volumen que contiene la cantidad (mL) | cantidad en mg ÷ concentración |
| Graduaciones en jeringa U-100 | volumen en mL × 100 |
| Alícuotas de esa cantidad por vial | contenido del vial ÷ cantidad en mg |

Ejemplo: un vial de 10 mg con 2 mL de diluyente queda a 5 mg/mL. 250 mcg son 0,25 mg, que están en 0,05 mL, es decir, 5 unidades en una jeringa U-100. El vial contiene 40 alícuotas de esa cantidad.

## Componentes

- **Calculadora** en Python (aritmética decimal exacta) y JavaScript.
- **Diagrama de jeringa U-100** en SVG, sin dependencias.
- **Esquema JSON para certificados de análisis (COA)** con validador.
- **Casos de referencia**: 312 entradas con su resultado esperado.
- **Flujo de trabajo CWL** que reproduce los casos de referencia.

## Cómo citar

Nexa Peptides. *peptide-reconstitution-calc*. Zenodo. [https://doi.org/10.5281/zenodo.24614427](https://doi.org/10.5281/zenodo.24614427)
