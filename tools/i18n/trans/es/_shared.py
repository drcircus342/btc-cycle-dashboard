# -*- coding: utf-8 -*-
"""Apartados comunes en español: etiquetas alt, aria-label y placeholder de todas las páginas."""

ALTS = {
    "Main menu": "Menú principal",
    "Open menu": "Abrir menú",
    "Contents": "Contenido",
    "Language": "Idioma",
    # altcoins
    "10-day trend": "tendencia a 10 días",
    "Bitcoin dominance from 2013 to now": "dominancia de Bitcoin de 2013 a hoy",
    "Category": "Categoría",
    "Currency": "Divisa",
    "Search coins": "Buscar monedas",
    "Search name or ticker": "Buscar nombre o ticker",
    "Sort by": "Ordenar por",
    # bottom
    "Bitcoin weekly closes with the current price marked": "cierres semanales de Bitcoin con el precio actual marcado",
    "Bottom similarity gauge, red at 0 through green at 100": "medidor de similitud con el suelo, rojo en 0 y verde en 100",
    "Chart range": "rango del gráfico",
    "Drawdown paths after past cycle highs, with the crisis events that formed each bottom marked": "trayectorias de caída tras los techos de ciclos pasados, con los eventos de crisis que formaron cada suelo marcados",
    # cashflow
    "Account and tax preset": "preset de cuenta e impuestos",
    "Adjust expected yield": "ajustar el rendimiento esperado",
    "Adjust growth rate": "ajustar la tasa de crecimiento",
    "Adjust period": "ajustar el periodo",
    "Adjust projection yield": "ajustar el rendimiento de la proyección",
    "Dividend reinvestment": "reinversión de dividendos",
    "Tax basis": "base fiscal",
    # halving
    "Display currency": "divisa de visualización",
    "Month to sell": "mes de venta",
    "Months after the halving to start buying": "meses tras el halving para empezar a comprar",
    "Price across the 500 days before and after each halving, rebased to 1.0× 500 days before": "precio en los 500 días anteriores y posteriores a cada halving, rebasado a 1.0× 500 días antes",
    "Progress from the 4th to the 5th halving": "progreso del 4.º al 5.º halving",
    "Simulation strategy": "estrategia de simulación",
    "Y-axis scale": "escala del eje Y",
    # index
    "Bitcoin MVRV Z-Score history: the green below-zero cheap zone, the orange 2-3 sell-review band, the red 3-plus overheated zone, and a pin at each cycle's lowest reading": "historial del MVRV Z-Score de Bitcoin: la zona verde barata por debajo de cero, la banda naranja 2-3 de revisar venta, la zona roja de 3 o más sobrecalentada y un pin en la lectura más baja de cada ciclo",
    "Bitcoin Mayer Multiple with 0.8 cheap and 2.4 overheated bands": "Mayer Multiple de Bitcoin con bandas de 0.8 barato y 2.4 sobrecalentado",
    "Bitcoin power law rainbow chart with six time-shifted bands, halving lines and the projection to 2030": "gráfico arcoíris de ley de potencia de Bitcoin con seis bandas desplazadas en el tiempo, líneas de halving y proyección a 2030",
    "Bitcoin price with the 111-day average and twice the 350-day average, with past top crossovers marked": "precio de Bitcoin con la media de 111 días y el doble de la media de 350 días, con los cruces de techos pasados marcados",
    "Bitcoin price with the 200-week and 1,458-day moving averages and a heat strip of the price/200-week ratio": "precio de Bitcoin con las medias móviles de 200 semanas y 1.458 días y una tira de calor del ratio precio/200 semanas",
    "Cycle position gauge across four zones: accumulation, neutral, sell review, overheated": "medidor de posición del ciclo en cuatro zonas: acumulación, neutral, revisar venta, sobrecalentado",
    "Fear and greed index gauge": "medidor del índice de miedo y codicia",
    "Price multiple by days since each Bitcoin halving, cycles overlaid": "múltiplo de precio por días desde cada halving de Bitcoin, ciclos superpuestos",
    "Timeline from the 4th to the 5th halving showing the last peak and where we are now": "línea de tiempo del 4.º al 5.º halving con el último techo y dónde estamos ahora",
    "Where the current price sits against the power law trend line and the Low support line": "dónde está el precio actual frente a la línea de tendencia de ley de potencia y la línea de soporte Low",
    # peak
    "Adjust quantity": "ajustar la cantidad",
    "Bar chart of the BTC/gold ratio at the 2017, 2021 and 2025 peaks and now": "gráfico de barras del ratio BTC/oro en los techos de 2017, 2021 y 2025 y ahora",
    "Choose a cycle": "elegir un ciclo",
    "Comic preview that changes with the predicted multiple": "vista previa del cómic que cambia con el múltiplo previsto",
    "Custom target ratio in ounces": "ratio objetivo personalizado en onzas",
    "Custom target share in percent": "cuota objetivo personalizada en porcentaje",
    "Extension set": "juego de extensiones",
    "Fear &amp; Greed Index adjust": "ajustar el Índice de Miedo y Codicia",
    "Fear &amp; Greed Index value": "valor del Índice de Miedo y Codicia",
    "First target": "primer objetivo",
    "First weight": "primer peso",
    "Futures funding (8h) adjust": "ajustar la financiación de futuros (8 h)",
    "Futures funding (8h) value": "valor de la financiación de futuros (8 h)",
    "Gold and bitcoin price curves for each cycle with the lag between the two highs": "curvas de precio del oro y de Bitcoin por ciclo con el desfase entre los dos máximos",
    "Gold price per ounce in USD": "precio del oro por onza en USD",
    "MVRV Z-Score adjust": "ajustar el MVRV Z-Score",
    "MVRV Z-Score value": "valor del MVRV Z-Score",
    "Multiple presets": "presets de múltiplo",
    "NUPL (long-term holder profit) adjust": "ajustar el NUPL (beneficio de largo plazo)",
    "NUPL (long-term holder profit) value": "valor del NUPL (beneficio de largo plazo)",
    "Overheating score gauge": "medidor de la puntuación de sobrecalentamiento",
    "Pi Cycle Top ratio adjust": "ajustar el ratio del Pi Cycle Top",
    "Pi Cycle Top ratio value": "valor del ratio del Pi Cycle Top",
    "Price vs 200-week MA adjust": "ajustar el precio frente a la MM de 200 semanas",
    "Price vs 200-week MA value": "valor del precio frente a la MM de 200 semanas",
    "Puell Multiple adjust": "ajustar el Puell Multiple",
    "Puell Multiple value": "valor del Puell Multiple",
    "Second target": "segundo objetivo",
    "Second weight": "segundo peso",
    "Target ratio": "ratio objetivo",
    "Third target": "tercer objetivo",
    "Third weight": "tercer peso",
    "auto": "auto",
    # strategies
    "Add Arthur Hayes to comparison": "añadir a Arthur Hayes a la comparación",
    "Add Benjamin Cowen to comparison": "añadir a Benjamin Cowen a la comparación",
    "Add Cathie Wood to comparison": "añadir a Cathie Wood a la comparación",
    "Add Michael Saylor to comparison": "añadir a Michael Saylor a la comparación",
    "Add Peter Brandt to comparison": "añadir a Peter Brandt a la comparación",
    "Add PlanB to comparison": "añadir a PlanB a la comparación",
    "Add Raoul Pal to comparison": "añadir a Raoul Pal a la comparación",
    "Add Willy Woo to comparison": "añadir a Willy Woo a la comparación",
    "Backtest buy rule": "regla de compra del backtest",
    "Backtest sell rule": "regla de venta del backtest",
    "Buy threshold slider": "control del umbral de compra",
    "Buy threshold value": "valor del umbral de compra",
    "Chart vertical scale": "escala vertical del gráfico",
    "End month": "mes final",
    "Market indicators on the last date": "indicadores de mercado en la última fecha",
    "Sell threshold slider": "control del umbral de venta",
    "Sell threshold value": "valor del umbral de venta",
    "Share link": "enlace para compartir",
    "Show on chart": "mostrar en el gráfico",
    "Start month": "mes inicial",
    "Strategy type filter": "filtro por tipo de estrategia",
    "e.g. 200-week MA three-stage buy": "p. ej., compra en tres etapas en la MM de 200 semanas",
    "e.g. 200-week MA, realized price, Fear &amp; Greed": "p. ej., MM de 200 semanas, precio realizado, Miedo y Codicia",
    "e.g. I cannot time the bottom, so I buy in ranges": "p. ej., no puedo medir el suelo, así que compro por rangos",
    "e.g. buy a third of the cash at -10% below the 200-week MA, another third at -20%": "p. ej., compra un tercio del efectivo a -10% bajo la MM de 200 semanas y otro tercio a -20%",
    "e.g. take 30% off at +150% above the 200-week MA, then sell 5% a month after one year": "p. ej., retira un 30% a +150% sobre la MM de 200 semanas y después vende un 5% al mes tras un año",
    # why-bitcoin
    "Accumulation period": "periodo de acumulación",
    "Adjust annual inflation": "ajustar la inflación anual",
    "Choose assets shown": "elegir los activos mostrados",
    "Infographic of how bitcoin is created and secured in four steps: sign and send a transaction with your private key without a bank, mine new coins by spending real electricity and computation, verify the same ledger across tens of thousands of nodes, and chain blocks irreversibly under a fixed 21 million cap": "infografía de cómo se crea y se asegura Bitcoin en cuatro pasos: firmar y enviar una transacción con tu clave privada sin banco, minar monedas nuevas gastando electricidad y cálculo reales, verificar el mismo libro en decenas de miles de nodos y encadenar bloques de forma irreversible bajo un tope fijo de 21 millones",
    "Quick assumptions": "supuestos rápidos",
}


# CTA-box titles that sit outside the segment list.
POST_GLOBAL = [
    ("<strong>How\\ far\\ from\\ the\\ average\\?</strong>", "<strong>¿A qué distancia de la media?</strong>"),
    ("<strong>Before\\ the\\ release</strong>", "<strong>Antes de la publicación</strong>"),
    ("<strong>Run\\ it\\ with\\ your\\ own\\ numbers</strong>", "<strong>Pruébalo con tus propias cifras</strong>"),
    ("<strong>Dominance\\ next\\ to\\ the\\ altcoin\\ tape</strong>", "<strong>La dominancia junto al mercado de altcoins</strong>"),
    ("<strong>Tax\\ changes\\ the\\ answer</strong>", "<strong>El impuesto cambia la respuesta</strong>"),
    ("<strong>Model\\ the\\ sale\\ after\\ tax</strong>", "<strong>Modela la venta después de impuestos</strong>"),
    ("<strong>Put\\ a\\ multiple\\ against\\ the\\ live\\ price</strong>", "<strong>Pon un múltiplo frente al precio en vivo</strong>"),
    ("<strong>Change\\ the\\ starting\\ point\\ yourself</strong>", "<strong>Cambia tú mismo el punto de partida</strong>"),
    ("<strong>Test\\ it\\ on\\ real\\ history</strong>", "<strong>Pruébalo con el historial real</strong>"),
    ("<strong>Change\\ the\\ target\\ and\\ the\\ yield</strong>", "<strong>Cambia el objetivo y el rendimiento</strong>"),
    ("<strong>From\\ yield\\ to\\ money\\ in\\ hand</strong>", "<strong>Del rendimiento al dinero en la mano</strong>"),
    ("<strong>Dollar\\ moves,\\ drawdown\\ in\\ your\\ currency</strong>", "<strong>Movimientos del dólar y caída en tu divisa</strong>"),
    ("<strong>Supply\\ is\\ only\\ half\\ the\\ story</strong>", "<strong>La oferta es solo la mitad de la historia</strong>"),
    ("<strong>Sentiment\\ plus\\ numbers</strong>", "<strong>Sentimiento más cifras</strong>"),
    ("<strong>Try\\ your\\ own\\ high\\ and\\ low</strong>", "<strong>Prueba tu propio máximo y mínimo</strong>"),
    ("<strong>Size\\ the\\ risk\\ before\\ the\\ event</strong>", "<strong>Dimensiona el riesgo antes del evento</strong>"),
    ("<strong>Where\\ are\\ we\\ in\\ the\\ cycle\\?</strong>", "<strong>¿Dónde estamos en el ciclo?</strong>"),
    ("<strong>Work\\ back\\ from\\ the\\ after\\-tax\\ target</strong>", "<strong>Parte del objetivo después de impuestos</strong>"),
    ("<strong>Read\\ it\\ next\\ to\\ the\\ others</strong>", "<strong>Léelo junto a los demás</strong>"),
    ("<strong>Account\\ type,\\ then\\ product</strong>", "<strong>Primero la cuenta, después el producto</strong>"),
    ("<strong>Every\\ bottom\\ indicator\\ on\\ one\\ screen</strong>", "<strong>Todos los indicadores de suelo en una pantalla</strong>"),
    ("<strong>Test\\ the\\ weights\\ first</strong>", "<strong>Prueba primero los pesos</strong>"),
    ("<strong>Check\\ it\\ with\\ the\\ other\\ bottom\\ indicators</strong>", "<strong>Compruébalo con los demás indicadores de suelo</strong>"),
    ("<strong>Flows\\ next\\ to\\ the\\ price</strong>", "<strong>Los flujos junto al precio</strong>"),
]


# Chrome común (navegación, pie de página) para las páginas construidas desde /en/.
SHARED = {
    "Skip to content":
        """Saltar al contenido""",
    "<span class=\"brand-mark\" aria-hidden=\"true\">₿</span> BT Cycle <span class=\"brand-sub\">BTCYCLE</span>":
        """<span class="brand-mark" aria-hidden="true">₿</span> BT Cycle <span class="brand-sub">BTCYCLE</span>""",
    "Dashboard":
        """Panel""",
    "Bottom":
        """Suelo""",
    "Peak":
        """Techo""",
    "Halving":
        """Halving""",
    "Wallets":
        """Billeteras""",
    '<a href="/en/guides/">All guides</a>':
        """<a href="/en/guides/">Todas las guías</a>""",
    '<a href="/en/wallets.html">Wallet comparison</a>':
        """<a href="/en/wallets.html">Comparativa de carteras</a>""",
    '<a href="/en/strategies.html">Strategy comparison</a>':
        """<a href="/en/strategies.html">Comparativa de estrategias</a>""",
    "Altcoins":
        """Altcoins""",
    "Cashflow":
        """Flujo de caja""",
    "Why Bitcoin":
        """Por qué Bitcoin""",
    "Guides":
        """Guías""",
    "About":
        """Acerca de""",
    "Contact":
        """Contacto""",
    "Free tools and guides for reading the Bitcoin cycle in numbers. Not a buy signal — a calculator so you can decide for yourself.":
        """Herramientas y guías gratuitas para leer el ciclo de Bitcoin en cifras. No es una señal de compra: es una calculadora para que decidas tú.""",
    "Tools":
        """Herramientas""",
    "<a href=\"/en/bottom.html\">Bottom dashboard</a>":
        """<a href="/en/bottom.html">Panel de suelo</a>""",
    "<a href=\"/en/peak.html\">Peak predictor</a>":
        """<a href="/en/peak.html">Predictor de techo</a>""",
    "<a href=\"/en/halving.html\">Halving &amp; cycle</a>":
        """<a href="/en/halving.html">Halving y ciclo</a>""",
    "<a href=\"/en/altcoins.html\">Altcoin top 30</a>":
        """<a href="/en/altcoins.html">Top 30 altcoins</a>""",
    "<a href=\"/en/cashflow.html\">Cashflow calculator</a>":
        """<a href="/en/cashflow.html">Calculadora de flujo de caja</a>""",
    "<a href=\"/en/why-bitcoin.html\">Why Bitcoin</a>":
        """<a href="/en/why-bitcoin.html">Por qué Bitcoin</a>""",
    "Site":
        """Sitio""",
    "<a href=\"/en/guides/\">Guides</a>":
        """<a href="/en/guides/">Guías</a>""",
    "<a href=\"/en/about.html\">About &amp; data sources</a>":
        """<a href="/en/about.html">Acerca de y fuentes de datos</a>""",
    "<a href=\"/contact.html\">Contact</a>":
        """<a href="/contact.html">Contacto</a>""",
    "<a href=\"/en/privacy.html\">Privacy policy</a>":
        """<a href="/en/privacy.html">Política de privacidad</a>""",
    "<a href=\"/en/terms.html\">Terms of use</a>":
        """<a href="/en/terms.html">Términos de uso</a>""",
    "For information only; not investment advice. Prices may be delayed or inaccurate. © <span data-year>2026</span> BT Cycle. All rights reserved.":
        """Solo información; no es asesoramiento de inversión. Los precios pueden ir con retraso o ser inexactos. © <span data-year>2026</span> BT Cycle. Todos los derechos reservados.""",
}
