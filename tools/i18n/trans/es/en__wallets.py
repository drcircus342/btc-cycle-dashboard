# -*- coding: utf-8 -*-
import re
"""Carteras /es/wallets.html — Español (fuente: en/wallets.html). IDs: tools/i18n/segments/en__wallets.json"""

ATTRS = {
    "title": """Comparativa de carteras de Bitcoin: 3 tipos y 4 pasos | BT Cycle""",
    "meta:description": """Una guía de carteras de Bitcoin para quien no sabe qué es una cartera. Carteras de exchange, móviles y físicas comparadas con imágenes y escalas, los cuatro pasos para mover monedas a tu propia cartera, una lista de control contra errores y un selector de cartera en 10 segundos.""",
    "meta:keywords": """cartera bitcoin, comparativa carteras, mejor cartera bitcoin, BlueWallet, Ledger Nano, Trezor Safe 3, retirada exchange, cómo enviar bitcoin, frase semilla, cartera fría, cartera caliente, autocustodia""",
    "meta:author": """Chiyong Kim | Operador de BT Cycle""",
    "meta:og:title": """Comparativa de carteras de Bitcoin: 3 tipos y 4 pasos | BT Cycle""",
    "meta:og:description": """Una cartera no es un cubo de monedas, sino un llavero. Tres tipos comparados en imágenes y los cuatro pasos para mover monedas sin perderlas.""",
    "meta:twitter:title": """Carteras de Bitcoin en 3 minutos y una transferencia segura""",
    "meta:twitter:description": """Carteras de exchange, móviles y físicas en imágenes, más una lista de control de cuatro pasos que evita el error habitual.""",
}

ALTS = {
    "Amount held": """Importe en cartera""",
    "Holding purpose": """Motivo de la custodia""",
}

LD = {
    "Bitcoin wallet comparison: 3 wallet types and 4 transfer steps": """Comparativa de carteras de Bitcoin: 3 tipos y 4 pasos""",
    "Compares exchange, mobile and hardware wallets for beginners with pictures and gauges, and sets out the four steps that move bitcoin from an exchange to your own wallet.":
        """Compara carteras de exchange, móviles y físicas para principiantes con imágenes y escalas, y explica los cuatro pasos que llevan bitcoin del exchange a tu propia cartera.""",
    "Wallet comparison": """Comparativa de carteras""",
    "Four steps to move bitcoin from an exchange to your own wallet": """Cuatro pasos para llevar bitcoin del exchange a tu cartera""",
    "The order that moves bitcoin from an exchange to your own wallet safely, where a small test transfer and a network check prevent an irreversible mistake.":
        """El orden que lleva bitcoin del exchange a tu cartera con seguridad, donde una prueba pequeña y la comprobación de la red evitan un error irreversible.""",
    "A wallet to hold the bitcoin (mobile or hardware)": """Una cartera para el bitcoin (móvil o física)""",
    "An exchange account": """Una cuenta en un exchange""",
    "Copy the receiving address from your wallet": """Copiar la dirección de recepción de tu cartera""",
    "Tap Receive in the wallet app and copy the address that starts with bc1q. That address works as your account number.":
        """Toca Recibir en la app y copia la dirección que empieza por bc1q. Esa dirección hace de número de cuenta.""",
    "Check that the network says Bitcoin (BTC) on the exchange": """Comprobar que la red diga Bitcoin (BTC) en el exchange""",
    "On the exchange withdrawal screen keep the coin on BTC, set the network to Bitcoin (BTC) and paste the address. Any other network cannot be recovered.":
        """En la pantalla de retirada deja la moneda en BTC, pon la red en Bitcoin (BTC) y pega la dirección. Cualquier otra red no se puede recuperar.""",
    "Send a small test amount first": """Enviar primero un importe pequeño de prueba""",
    "Send $10-20 before the full amount and confirm the deposit appears in the wallet. It is usually recorded within ten minutes and credited after two or three confirmations.":
        """Envía 10–20 $ antes del total y comprueba que el ingreso aparece en la cartera. Suele registrarse en unos diez minutos y se abona tras dos o tres confirmaciones.""",
    "Send the rest and write the seed phrase on paper": """Enviar el resto y escribir la frase semilla en papel""",
    "Send the remaining amount, then write the 12-24 seed words on paper in order and keep the sheets in two separate places. Never photograph them or store them in a messenger, a notes app or the cloud.":
        """Envía el resto, escribe las 12–24 palabras en orden en papel y guarda las hojas en dos lugares separados. Nunca las fotografíes ni las guardes en un mensajero, una app de notas o la nube.""",
    "If I lose my phone, are the coins gone?": """Si pierdo el teléfono, ¿se pierden las monedas?""",
    "No. The coins are recorded on the blockchain, not on the phone. Install the same wallet app on a new phone and enter the 12-24 seed words in order and the same wallet comes back. Lose the seed words as well and nothing can restore it; with an exchange app, account login and identity verification restore access.":
        """No. Las monedas están en el registro de la blockchain, no en el teléfono. Instala la misma app en un teléfono nuevo, escribe las 12–24 palabras en orden y la cartera vuelve. Si también pierdes las palabras, nada lo recupera; con una app de exchange, el acceso vuelve con el inicio de sesión y la verificación de identidad.""",
    "How much does a Bitcoin transfer cost?": """¿Cuánto cuesta una transferencia de Bitcoin?""",
    "It depends on how busy the network is. The recommended fee on 14 December 2026 was 1 sat/vB, when an ordinary transfer cost about $0.10-0.20. When blocks fill, the same transfer can cost thousands of won. Exchanges charge their own withdrawal fee on top, which does not apply between your own wallets.":
        """Depende de lo ocupada que esté la red. El 14 de diciembre de 2026 la comisión recomendada era 1 sat/vB y una transferencia normal costaba unos 0,10–0,20 $. Cuando los bloques se llenan, la misma transferencia cuesta miles de wones. El exchange cobra además su comisión de retirada, que no se aplica entre tus propias carteras.""",
    "Why is a small test transfer necessary?": """¿Por qué hace falta una prueba pequeña?""",
    "Because a Bitcoin transfer cannot be cancelled. One wrong character or the wrong network and the coins cannot be recovered, so a small first transfer keeps the cost of a mistake small.":
        """Porque una transferencia de Bitcoin no se puede cancelar. Un carácter equivocado o la red incorrecta y las monedas no se recuperan; una primera transferencia pequeña mantiene bajo el coste de un error.""",
    "Can I just leave the coins on the exchange?": """¿Puedo dejar las monedas en el exchange?""",
    "For small amounts you trade often, an exchange wallet is convenient. But the exchange holds the keys, so if it halts withdrawals or fails, you cannot take the coins out. Money you keep for years belongs in a wallet where you hold the keys.":
        """Para importes pequeños y compraventa frecuente, la cartera del exchange es cómoda. Pero las llaves las tiene el exchange: si bloquea las retiradas o falla, no puedes sacar las monedas. El dinero que guardas años pertenece a una cartera cuyas llaves son tuyas.""",
    "What happens if I lose the seed phrase?": """¿Qué pasa si pierdo la frase semilla?""",
    "The seed phrase is the only spare key. Without it, a broken device or a lost phone means the assets cannot be reached, and no support desk can restore them. Anyone who asks you for it is a scammer.":
        """La frase semilla es la única llave de repuesto. Sin ella, un dispositivo roto o un teléfono perdido dejan los activos fuera de alcance y ningún soporte puede recuperarlos. Quien te la pida es un estafador.""",
    "Bitcoin wallets in 3 minutes, then move coins safely": """Carteras de Bitcoin en 3 minutos y una transferencia segura""",
    "A wallet is not a bucket for coins but a holder for keys. Compare three wallet types in pictures, then follow the four steps that move coins without a lost transfer.":
        """Una cartera no es un cubo de monedas, sino un llavero. Compara tres tipos en imágenes y sigue los cuatro pasos que evitan perder una transferencia.""",
}

POST = [
    (r">How the public Bitcoin ledger relates to my wallet<", ">Cómo se relaciona el registro público de Bitcoin con mi cartera<"),
    (r"The public blockchain ledger on the left records who owns which coins; my wallet on the right holds the key that can move them\. The wallet signs a transaction with the key and sends it to the ledger, and reads the balance back from the ledger\.",
     "El registro público de la blockchain, a la izquierda, anota quién posee cada moneda; mi cartera, a la derecha, guarda la llave que las mueve. La cartera firma la transacción con la llave, la envía al registro y lee el saldo de vuelta."),
    (r">Blockchain public ledger<", ">Registro público de la blockchain<"),
    (r">Where the coins are actually recorded<", ">Donde se anotan realmente las monedas<"),
    (r">Block #902,113<", ">Bloque n.º 902.113<"),
    (r">Block #902,114<", ">Bloque n.º 902.114<"),
    (r">Block #902,115<", ">Bloque n.º 902.115<"),
    (r">Same copy<", ">Misma copia<"),
    (r">Thousands of nodes<", ">Miles de nodos<"),
    (r">A block every 10 minutes · nobody can rewrite it<", ">Un bloque cada 10 minutos · nadie puede reescribirlo<"),
    (r"① signed with the key", "① firmado con la llave"),
    (r"② balance read back", "② saldo leído de vuelta"),
    (r">My wallet \(app or device\)<", ">Mi cartera (app o dispositivo)<"),
    (r">Keys only · no coins here<", ">Solo llaves · aquí no hay monedas<"),
    (r">Key holder<", ">Llavero<"),
    (r">Seed phrase =<", ">Frase semilla =<"),
    (r">spare key<", ">llave de repuesto<"),
    (r">Delete the app, coins stay\.<", ">Borra la app y las monedas siguen.<"),
    (r">Lose the key, they stay locked\.<", ">Pierde la llave y quedan encerradas.<"),
    (r">Network</text>", ">Red</text>"),
    (r">Confirmed, then the rest<", ">Confirmado, luego el resto<"),
    (r">On paper, in two places<", ">En papel, en dos lugares<"),
    (re.escape('>$750–7,500</button>'), '>$750–7.500</button>'),
    # Kurzfassung in den drei Karten (steht in <b> neben einem <p>)
    (re.escape('>Your coins sit in a ledger<'), '>Tus monedas están en el registro<'),
    (re.escape('>A wallet is a key holder<'), '>Una cartera es un llavero<'),
    (re.escape('>The spare key is the seed phrase<'), '>La llave de repuesto es la frase semilla<'),
]

PAGE = {
    # ---- Portada
    14: """La cartera de Bitcoin, paso a paso""",
    15: """Carteras de Bitcoin en <span class="hl">3 minutos</span> y una transferencia segura""",
    16: """Una cartera no es un cubo que guarda monedas: es el <strong>llavero</strong> que te permite sacarlas.
        Sin jerga: mira las imágenes y sigue el orden que evita un error al enviar.""",
    17: """<span class="cf-fact"><strong>3 tipos</strong> de cartera</span>
        <span class="cf-fact"><strong>4 pasos</strong> para moverlas</span>
        <span class="cf-fact">Elegir cartera en <strong>10 segundos</strong></span>
        <span class="cf-fact">Datos a <strong>2026.12.14</strong></span>""",
    18: """<a class="btn btn-sm btn-primary" href="#move">Ver los 4 pasos →</a>
        <a class="btn btn-sm" href="#finder">Elegir cartera en 10 segundos →</a>
        <a class="btn btn-sm btn-ghost" href="#types">Los 3 tipos de cartera →</a>
        <a class="btn btn-sm btn-ghost" href="#faq">5 preguntas de principiante →</a>""",

    # ---- Resumen
    19: """No dentro de la cartera, sino en el registro público llamado blockchain.""",
    20: """No guarda monedas: guarda la llave que abre tu registro.""",
    21: """12 a 24 palabras. Si las pierdes, se acabó; si las enseñas, también.""",

    # ---- 01 Imagen
    22: """01 · Entenderlo en una imagen""",
    23: """Dónde está una cartera de Bitcoin y qué hace""",
    24: """Esta imagen explica por qué borrar la aplicación no borra tus monedas.""",
    25: """Piénsalo como un banco""",
    26: None,
    27: """Desliza en horizontal para ver la imagen más grande.""",
    28: """<strong>Resumen en una línea</strong> — el registro de la izquierda dice quién posee qué, idéntico en miles de máquinas del mundo; la cartera de la derecha solo guarda la llave que llega a ese registro.
          Se parece menos a un banco que custodia tu saldo y más a <strong>la llave de tu propia caja fuerte, en tu bolsillo</strong>.""",

    # ---- Cartera de exchange
    29: """① Cartera de exchange""",
    30: """Cuentas en Coinbase · Kraken · Binance""",
    31: """«Un banco que lo guarda por ti» <em>— usas la ventanilla, ellos tienen las llaves</em>""",
    32: """Sin llaves propias · las guarda el exchange""",
    33: """Con registrarte basta, y comprar y vender por dinero es lo más fácil aquí. Pero las llaves no son tuyas: si el exchange bloquea las retiradas, no llegas a tu dinero.""",
    34: """<span>Comodidad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:100%"></span></i><b>100</b>""",
    35: """<span>Seguridad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:35%;--c:#38bdf8"></span></i><b>35</b>""",
    36: """<b>Para quién</b> · quien empieza, importes pequeños, compraventa frecuente""",

    # ---- Cartera móvil
    37: """② Cartera móvil""",
    38: """BlueWallet y otras apps de teléfono (cartera caliente)""",
    39: """«La cartera del bolsillo» <em>— a mano, pero la llevas a todas partes</em>""",
    40: """Tus llaves · dentro de la app""",
    41: """Recibes y envías tú mismo desde una app gratuita. Si pierdes el teléfono, la frase semilla recupera la misma cartera en uno nuevo.""",
    42: """<span>Comodidad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:85%"></span></i><b>85</b>""",
    43: """<span>Seguridad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:65%;--c:#22c55e"></span></i><b>65</b>""",
    44: """<b>Para quién</b> · menos de 750 $, bitcoin que gastas como dinero de bolsillo""",

    # ---- Cartera física
    45: """③ Cartera física""",
    46: """Ledger · Trezor, una cartera fría""",
    47: """«Una caja fuerte privada sin internet» <em>— el dinero grande va a la bóveda</em>""",
    48: """Tus llaves · dentro del dispositivo""",
    49: """Las llaves viven en un dispositivo pequeño que nunca toca internet. Conéctalo solo para enviar y confirma el importe y la dirección en su pantalla.""",
    50: """<span>Comodidad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:45%"></span></i><b>45</b>""",
    51: """<span>Seguridad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:95%;--c:#f7931a"></span></i><b>95</b>""",
    52: """<b>Para quién</b> · desde 7.500 $, bitcoin que dejarás años""",
    53: """Las notas de comodidad y seguridad no son una verdad absoluta: colocan las tres carteras lado a lado en una escala de 100.
        En seguridad pesa sobre todo una pregunta: ¿controlo yo las llaves?""",

    # ---- 02 Cuatro pasos
    54: """02 · La parte que importa""",
    55: """Mover monedas a tu propia cartera en <span style="color:var(--btc)">4 pasos</span>""",
    56: """El error de transferencia que más asusta a quien empieza. Si respetas el orden, casi nunca ocurre.""",
    57: """Irreversible · no se puede cancelar""",
    58: """Abrir la guía con imágenes paso a paso →""",
    59: """Copiar el enlace de la guía""",
    60: """Una edición detallada que se sigue solo con las imágenes · envíala a un amigo con un toque""",
    61: """Progreso <b id="wlDoneCount">0</b>/4 pasos""",
    62: """Empezar de nuevo""",
    63: """Copiar la dirección de recepción de tu cartera""",
    64: """<span class="wl-check-box" aria-hidden="true">✓</span>Paso hecho""",
    65: """En la primera pantalla de la app toca <strong>Recibir</strong> y aparece una dirección larga que empieza por <strong>bc1q…</strong>. Es tu número de cuenta.""",
    66: """<span class="wl-addr-tag">Ejemplo · no envíes nada aquí</span>
                  <span><span class="pfx">bc1q</span>h8v3xk2m9p4t7r6s5d0c2z8q1w7e4n3b6y9u</span>""",
    67: """El <strong style="color:var(--btc)">bc1q</strong> del principio identifica una dirección de bitcoin. Cambia en cada persona y la misma app puede crear otra.""",
    68: """<span class="wl-tip-i" aria-hidden="true">💡</span>
                  <span><b>No la escribas a mano.</b> Solo copiar y pegar. Un carácter equivocado y las monedas se van a esa dirección para siempre.</span>""",
    69: None,
    70: """Comprueba que la red diga <span>= Bitcoin (BTC)</span> en el exchange""",
    71: """<span class="wl-check-box" aria-hidden="true">✓</span>Paso hecho""",
    72: """En el exchange toca <strong>Retirar</strong> y rellena en este orden: ① moneda <strong>BTC</strong> ② red <strong>Bitcoin (BTC)</strong> ③ pega la dirección ④ importe.""",
    73: """<span class="wl-warn-i" aria-hidden="true">⚠</span>
                  <span><b>Otra red y las monedas se pierden.</b> BEP-20, ERC-20 o Lightning son sistemas distintos: las monedas nunca llegan a tu dirección y nadie las recupera, tampoco el exchange.</span>""",
    74: """<span class="wl-tip-i" aria-hidden="true">💡</span>
                  <span>Si la pantalla avisa de que una red equivocada no se puede recuperar, es normal. Léelo otra vez y continúa.</span>""",
    75: None,
    76: """Envía primero un importe pequeño y confirma que llega""",
    77: """<span class="wl-check-box" aria-hidden="true">✓</span>Paso hecho""",
    78: """Antes del total, envía solo <strong>10–20 $</strong>. Comprueba que el ingreso aparece en la cartera y que el saldo sube.""",
    79: """Suele registrarse en unos diez minutos y el exchange lo abona tras 2–3 confirmaciones. <strong>Cuenta con esperar 10–30 minutos.</strong>""",
    80: """<span class="wl-warn-i" aria-hidden="true">⚠</span>
                  <span><b>Si a los 30 minutos no aparece nada, no envíes otra vez.</b> Revisa primero el estado y la dirección en el historial de retiradas. Enviar dos veces es enviar el doble.</span>""",
    81: None,
    82: """Envía el resto y escribe la frase semilla en papel""",
    83: """<span class="wl-check-box" aria-hidden="true">✓</span>Paso hecho""",
    84: """Cuando llegue la prueba, envía lo que queda. Después escribe las <strong>12–24 palabras semilla</strong> que muestra la cartera, en orden, en papel. Es la única llave de repuesto de tus activos.""",
    85: """<span class="wl-warn-i" aria-hidden="true">📵</span>
                  <span><b>Sin fotos, sin mensajeros, sin notas, sin nube.</b> Una foto de la frase significa que las monedas desaparecen en cuanto comprometan el teléfono o la cuenta.</span>""",
    86: """<span class="wl-warn-i" aria-hidden="true">🚫</span>
                  <span><b>Quien te pida la frase semilla es un estafador, 100 %.</b> Ningún fabricante, exchange ni policía la pide.</span>""",
    87: """<span class="wl-tip-i" aria-hidden="true">📄</span>
                  <span>Escríbela en dos hojas y guárdalas en <b>dos lugares separados</b> (un cajón en casa, casa de tus padres). Así un incendio no se lleva las dos.</span>""",
    88: None,
    89: """<span class="wl-tip-i" aria-hidden="true">🎉</span>
        <span><b>Los cuatro pasos comprobados.</b> Mira la dirección de la cartera una vez más y confirma que la frase semilla está repartida en dos lugares.</span>""",
    90: """Las marcas se guardan solo en este navegador (nunca se envían a un servidor) y se borran en otro dispositivo o en una ventana privada.""",

    # ---- 03 Selector
    91: """03 · Encontrarla en 10 segundos""",
    92: """Dos respuestas y tu tipo de cartera está claro""",
    93: """Elige el importe y el propósito. El tipo y el modelo que encajan aparecen al momento.""",
    94: """No hay una única respuesta · cuenta tu situación""",
    95: """<b>P1.</b> ¿Cuánto bitcoin tienes?""",
    96: """Menos de 750 $""",
    97: """Más de 7.500 $""",
    98: """<b>P2.</b> ¿Cómo piensas guardarlo?""",
    99: """Compra y vendo a menudo""",
    100: """Lo guardo durante años""",
    101: """El importe se refiere al bitcoin que tienes ahora. Si piensas añadir, elige un nivel más.
            La recomendación es general y no es asesoramiento de inversión.""",
    102: """<em aria-hidden="true">👆</em>
            <b>Toca las dos preguntas de la izquierda</b>
            <span>En cuanto elijas, aquí aparecen la cartera recomendada y el motivo.</span>""",
    103: """03-2 · Comparación""",
    104: """Cuatro carteras populares de un vistazo""",
    105: """Seguridad y comodidad son relativas; los precios son los de la tienda oficial el 14 de diciembre de 2026.""",
    106: """Sin enlaces de afiliado""",
    107: """Cartera de exchange""",
    108: """Coinbase · Kraken · Binance""",
    109: """Gratis""",
    110: """Un banco que lo guarda por ti""",
    111: """Registro, transferencias y compraventa en una pantalla""",
    112: """Sin frase semilla que cuidar""",
    113: """Las llaves no son tuyas""",
    114: """Bloqueada si paran las retiradas o falla el servicio""",
    115: """<span>Seguridad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:35%;--c:#38bdf8"></span></i><b>35</b>""",
    116: """<span>Comodidad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:100%;--c:#f7931a"></span></i><b>100</b>""",
    117: """<span>Coste</span><b>Gratis · retirada aparte</b>""",
    118: """Cartera móvil · cartera caliente""",
    119: """BlueWallet""",
    120: """Gratis""",
    121: """La cartera del bolsillo""",
    122: """Tú guardas tus llaves""",
    123: """Gratis y de código abierto, iPhone y Android""",
    124: """Perder el teléfono o una app maliciosa es tu riesgo""",
    125: """Gestionas la frase semilla tú mismo""",
    126: """<span>Seguridad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:65%;--c:#22c55e"></span></i><b>65</b>""",
    127: """<span>Comodidad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:85%;--c:#f7931a"></span></i><b>85</b>""",
    128: """<span>Coste</span><b>0 $</b>""",
    129: """Cartera física · cartera fría""",
    130: """Ledger Nano S Plus""",
    131: """De pago""",
    132: """Una caja fuerte privada sin internet""",
    133: """Llaves dentro del dispositivo, confirmadas en su pantalla""",
    134: """USB-C a un PC o a un Android""",
    135: """No funciona sola en iPhone""",
    136: """Precio del dispositivo, envío y soporte en el extranjero""",
    137: """<span>Seguridad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:95%;--c:#f7931a"></span></i><b>95</b>""",
    138: """<span>Comodidad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:48%;--c:#f7931a"></span></i><b>48</b>""",
    139: """<span>Precio</span><b>Tienda oficial 69 $</b>""",
    140: """Cartera física · cartera fría""",
    141: """Trezor Safe 3""",
    142: """De pago""",
    143: """Una caja fuerte privada sin internet""",
    144: """El diseño abierto es su punto fuerte""",
    145: """Confirmación en la pantalla y los botones del dispositivo""",
    146: """No es táctil (dos botones)""",
    147: """Precio del dispositivo, envío y soporte en el extranjero""",
    148: """<span>Seguridad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:94%;--c:#f7931a"></span></i><b>94</b>""",
    149: """<span>Comodidad</span><i class="wl-g-track"><span class="wl-g-fill" style="width:50%;--c:#f7931a"></span></i><b>50</b>""",
    150: """<span>Precio</span><b>Tienda oficial 79 $</b>""",
    151: """Los precios son los de las tiendas oficiales el 14 de diciembre de 2026 (69 $ y 79 $), convertidos a 1.325 wones por dólar cuando la tienda los publica en wones.
        El envío, los impuestos y el tipo de cambio los cambian, y cada vendedor es distinto. Esta página no recomienda ningún producto ni recibe comisión. Consulta las especificaciones de cada fabricante.""",

    # ---- 04 FAQ
    152: """04 · Preguntas frecuentes""",
    153: """Las cinco preguntas que más hace quien empieza""",
    154: """Toca una pregunta para abrir la respuesta.""",
    155: """Incluye JSON-LD""",
    156: """<span class="wb-q-no">01</span>
            <span class="wb-q-text">
              <strong>Si pierdo el teléfono, ¿se pierden las monedas?</strong>
              <span class="wb-q-lead">No. Las monedas están en el registro, no en el teléfono. Con la frase semilla vuelven.</span>
            </span>""",
    157: """<strong>Las monedas siguen en el registro de la blockchain.</strong> Lo que perdiste es la carcasa que guardaba la llave: el teléfono. Instala la misma app en un teléfono nuevo y escribe las 12–24 palabras en orden, y la cartera vuelve.""",
    158: """<strong>Si también pierdes las palabras, se acabó.</strong> Una cartera no tiene «he olvidado mi contraseña». Las palabras deben estar en papel y debes recordar dónde está ese papel. Con una app de exchange, el acceso vuelve con el inicio de sesión y la verificación de identidad.""",
    159: """<span class="wb-q-no">02</span>
            <span class="wb-q-text">
              <strong>¿Cuánto cuesta una transferencia?</strong>
              <span class="wb-q-lead">Ahora unos 0,10–0,20 $ por envío. Con la red llena, miles de wones.</span>
            </span>""",
    160: """<strong>La comisión depende de lo ocupada que esté la red.</strong> El 14 de diciembre de 2026 la comisión recomendada era 1 sat/vB, con la red tranquila, y una transferencia normal costaba unos 0,10–0,20 $. Cuando se acumulan transacciones, el mismo envío cuesta miles de wones.""",
    161: """<strong>El exchange cobra además su comisión de retirada.</strong> Retirar de un exchange coreano como Upbit o Bithumb añade una comisión fija que aparece en la pantalla de retirada. Entre tus propias carteras no hay comisión de exchange, solo la de la red.""",
    162: """<strong>No cambies de red para ahorrar la comisión.</strong> Elegir una «red más barata» convierte el envío en otra moneda, no en bitcoin.""",
    163: """<span class="wb-q-no">03</span>
            <span class="wb-q-text">
              <strong>¿Por qué hace falta una prueba pequeña?</strong>
              <span class="wb-q-lead">Una transferencia no se cancela. La prueba limita a 10–20 $ el precio de un error.</span>
            </span>""",
    164: """<strong>Una transferencia de bitcoin, una vez enviada, no se puede cancelar.</strong> No existe «me equivoqué de destino, devuélvemelo» como en una transferencia bancaria. Con un desconocido al otro lado, menos todavía.""",
    165: """<strong>Un carácter o una red equivocados y las monedas se pierden.</strong> Incluso al copiar y pegar puede colarse un espacio, o el exchange puede tener preseleccionada otra red. Una prueba de 10–20 $ lo descubre a bajo precio.""",
    166: """<strong>Envía el resto cuando veas llegar la prueba.</strong> Enviarlo todo de una vez sin comprobar es el error más común de quien empieza.""",
    167: """<span class="wb-q-no">04</span>
            <span class="wb-q-text">
              <strong>¿Puedo dejar las monedas en el exchange?</strong>
              <span class="wb-q-lead">Para importes pequeños y compraventa, sí. Para una suma grande durante años, no.</span>
            </span>""",
    168: """<strong>La cartera del exchange no es tu caja fuerte: es una cuenta que el exchange te presta.</strong> El saldo de la pantalla no es bitcoin cuyas llaves tienes, sino un importe anotado a tu nombre en el libro del exchange.""",
    169: """<strong>Por eso, si el exchange detiene las retiradas, no puedes sacar las monedas.</strong> Han ocurrido hackeos, cierres y depósitos congelados, y sin tu propia llave no hay nada que hacer.""",
    170: """<strong>Una regla práctica.</strong> El dinero con el que operas se queda en el exchange; el dinero que vas a dejar meses o años va a tu cartera. Para importes grandes, una cartera física supera a la móvil.""",
    171: """<span class="wb-q-no">05</span>
            <span class="wb-q-text">
              <strong>¿Qué pasa si pierdo la frase semilla?</strong>
              <span class="wb-q-lead">Nada puede recuperarla. Por eso guardarla importa más que comprarla.</span>
            </span>""",
    172: """<strong>La frase semilla es la única llave de repuesto.</strong> Si el dispositivo se rompe o se pierde el teléfono, sin las palabras no hay acceso a los activos, y ningún soporte puede recuperarlos.""",
    173: """<strong>Si se la enseñas a alguien, en cambio, puede llevarse todo.</strong> La frase semilla no es una contraseña: es la llave misma. Las llamadas, mensajes y webs que la piden «para verificar» son estafas.""",
    174: """<strong>El orden seguro.</strong> ① escríbela a mano en papel ② comprueba el orden ③ repártela en dos lugares separados ④ no la dejes nunca en una foto, un mensajero, una app de notas o la nube. Con esos cuatro puntos basta.""",

    # ---- Cierre
    175: """También te puede interesar""",
    176: """<a class="related-item" href="/en/why-bitcoin.html"><span>Introducción</span><strong>Por qué existe Bitcoin — cómo funciona en 3 minutos</strong></a>
          <a class="related-item" href="/en/guides/bitcoin-wallet-transfer.html"><span>Guía</span><strong>Bitcoin a tu propia cartera en 4 pasos — pantalla a pantalla</strong></a>
          <a class="related-item" href="/en/bottom.html"><span>Herramienta</span><strong>Panel de suelo — ¿está barato ahora?</strong></a>""",
    177: """<strong>Aviso de inversión</strong> — Todas las cifras y textos de esta página son informativos y no son una recomendación de comprar o vender ningún activo ni producto de cartera.
      Las comisiones y precios son los de la fecha de referencia (2026.12.14) y pueden cambiar. La gestión de llaves y las decisiones de transferencia al usar una cartera son responsabilidad del usuario.
      Los criptoactivos son de alto riesgo y puedes perder todo el principal; cada decisión y su resultado son tuyos.
      <a href="/en/about.html#disclaimer">Aviso completo</a>""",
    196: """<span>Datos: CoinGecko, alternative.me, mempool.space</span>""",
}
