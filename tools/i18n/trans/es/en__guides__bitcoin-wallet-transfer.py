# -*- coding: utf-8 -*-
import re
"""Guía de transferencia /es/guides/bitcoin-wallet-transfer.html — Español (fuente: en/guides/bitcoin-wallet-transfer.html)"""

ATTRS = {
    "title": """Cómo llevar Bitcoin a tu propia cartera en 4 pasos, pantalla a pantalla | BT Cycle""",
    "meta:description": """Llevar bitcoin de un exchange a tu propia cartera (BlueWallet, Ledger) pantalla a pantalla. Comparativa de comisiones, la comprobación de la red Bitcoin, una prueba pequeña y el guardado de la frase semilla en cuatro pasos que se siguen solo con las imágenes.""",
    "meta:keywords": """cómo enviar bitcoin, retirada exchange, comisión retirada Binance, transferencia cartera bitcoin, BlueWallet recibir, red Bitcoin, travel rule, frase semilla, autocustodia""",
    "meta:author": """Chiyong Kim | Operador de BT Cycle""",
    "meta:og:title": """Cómo llevar Bitcoin a tu propia cartera en 4 pasos, pantalla a pantalla""",
    "meta:og:description": """Deja la red en Bitcoin, prueba con 10–20 $, escribe la frase semilla en papel. Una guía que se sigue con las imágenes, con comparativa de comisiones.""",
    "meta:twitter:title": """Bitcoin a tu propia cartera en 4 pasos""",
    "meta:twitter:description": """Una guía con imágenes, la comparativa de comisiones de los exchanges y la trampa de red que hace perder monedas.""",
}

ALTS = {
    "On this page": """En esta página""",
}

LD = {
    "How to move Bitcoin to your own wallet in 4 steps, screen by screen": """Cómo llevar Bitcoin a tu propia cartera en 4 pasos, pantalla a pantalla""",
    "The order for moving bitcoin from an exchange to your own wallet, drawn screen by screen: a fee comparison, the Bitcoin network check, a small test transfer and seed-phrase storage.":
        """El orden para llevar bitcoin de un exchange a tu propia cartera, dibujado pantalla a pantalla: comparativa de comisiones, comprobación de la red Bitcoin, una prueba pequeña y el guardado de la frase semilla.""",
    "Moving coins to your wallet": """Mover monedas a tu cartera""",
    "Move bitcoin from an exchange to your own wallet": """Llevar bitcoin de un exchange a tu propia cartera""",
    "Four steps that move bitcoin from an exchange to your own wallet safely: copy the address, check the network, test with a small amount, then send the rest and store the seed phrase.":
        """Cuatro pasos que llevan bitcoin del exchange a tu cartera con seguridad: copiar la dirección, comprobar la red, probar con un importe pequeño, enviar el resto y guardar la frase semilla.""",
    "Copy the bc1q receiving address from the wallet app": """Copiar la dirección bc1q de recepción en la app""",
    "In a wallet such as BlueWallet or Ledger Live, tap Receive and copy the address that starts with bc1q.":
        """En una cartera como BlueWallet o Ledger Live, toca Recibir y copia la dirección que empieza por bc1q.""",
    "Check the network says Bitcoin (BTC) on the exchange": """Comprobar que la red diga Bitcoin (BTC) en el exchange""",
    "Paste the address on the exchange withdrawal screen and make sure the network is Bitcoin (BTC). BEP-20, ERC-20 or Lightning cannot be recovered.":
        """Pega la dirección en la pantalla de retirada del exchange y comprueba que la red sea Bitcoin (BTC). BEP-20, ERC-20 o Lightning no se recuperan.""",
    "Send a small amount first and confirm it arrives": """Enviar primero un importe pequeño y confirmar que llega""",
    "Send $10-20 before the full amount and check that the deposit appears in the wallet. It usually takes 10-30 minutes.":
        """Envía 10–20 $ antes del total y comprueba que el ingreso aparece en la cartera. Suele tardar 10–30 minutos.""",
    "Send the rest and write the seed phrase on paper": """Enviar el resto y escribir la frase semilla en papel""",
    "Once the test has arrived, send the remaining amount, then write the 12-24 seed words on paper in order and keep the sheets in two separate places.":
        """Cuando llegue la prueba, envía el resto, escribe las 12–24 palabras en orden en papel y guarda las hojas en dos lugares separados.""",
    "Korea's 22% crypto tax — when and how much": """El impuesto coreano del 22 % a los criptoactivos — cuándo y cuánto""",
    "Bitcoin: moving it to your own wallet in 4 steps": """Bitcoin a tu propia cartera en 4 pasos""",
    "You do not have to read this. <strong>Follow the screen pictures.</strong> One wrong network choice and the coins never come back, so every step is drawn out in order.":
        """No hace falta leerlo. <strong>Sigue las imágenes.</strong> Una red equivocada y las monedas no vuelven nunca, así que cada paso está dibujado en orden.""",
}

POST = [
    # Imagen 1
    (r">Copying the receiving address in a wallet app<", ">Copiar la dirección de recepción en una app de cartera<"),
    (r"On the wallet app's Receive screen, the copy button and the bc1q address beside it are highlighted in green\.",
     "En la pantalla Recibir de la app, el botón de copiar y la dirección bc1q de al lado aparecen resaltados en verde."),
    (r">← Receive<", ">← Recibir<"),
    (r">My bitcoin address<", ">Mi dirección de bitcoin<"),
    (r">Copy address<", ">Copiar dirección<"),
    (r">Only this address receives · delete the app and the coins stay<", ">Solo esta dirección recibe · borra la app y las monedas siguen<"),
    (r">Tap Receive<", ">Toca Recibir<"),
    (r">At the bottom of the wallet's first screen<", ">En la parte inferior de la primera pantalla<"),
    (r">bc1q… is your account number<", ">bc1q… es tu número de cuenta<"),
    (r">The QR is for checking; use the text<", ">El QR es para comprobar; usa el texto<"),
    (r">Tap “Copy address”<", ">Toca «Copiar dirección»<"),
    (r">Never type it by hand\. One wrong<", ">No la escribas a mano. Un carácter<"),
    (r">character sends the coins there for good<", ">equivocado manda las monedas ahí para siempre<"),
    (r">Addresses differ per person, and you can make a new one\.<", ">Las direcciones cambian en cada persona y puedes crear otra.<"),
    (r">A receiving address only receives\. It cannot send\.<", ">Una dirección de recepción solo recibe. No puede enviar.<"),
    # Imagen 2
    (r">Choosing Bitcoin as the network on an exchange withdrawal screen<", ">Elegir Bitcoin como red en la pantalla de retirada de un exchange<"),
    (r"An exchange withdrawal screen\. In the network list Bitcoin \(BTC\) is marked green while BEP-20, ERC-20 and Lightning carry a red cross\. The place to paste the bc1q address is marked\.",
     "Una pantalla de retirada de un exchange. En la lista de redes, Bitcoin (BTC) aparece en verde y BEP-20, ERC-20 y Lightning llevan una cruz roja. Está marcado dónde pegar la dirección bc1q."),
    (r">exchange\.com / withdraw<", ">exchange.com / retirar<"),
    (r">Withdraw BTC<", ">Retirar BTC<"),
    (r">A withdrawal cannot be cancelled once submitted<", ">Una retirada no se puede cancelar una vez enviada<"),
    (r">Network</text>", ">Red</text>"),
    (r">✓ this one<", ">✓ esta<"),
    (r">✕ choose this and coins vanish<", ">✕ elige esto y las monedas se pierden<"),
    (r">Receiving address<", ">Dirección de recepción<"),
    (r">Paste<", ">Pegar<"),
    (r">Amount<", ">Importe<"),
    (r">≈ \$15<", ">≈ 15 $<"),
    (r">Submit withdrawal<", ">Enviar retirada<"),
    (r">② Does it say Bitcoin\?<", ">② ¿Dice Bitcoin?<"),
    (r">Read it with your own eyes<", ">Léelo con tus propios ojos<"),
    (r">BEP-20 and ERC-20 are other coins<", ">BEP-20 y ERC-20 son otras monedas<"),
    (r">① Paste the address<", ">① Pega la dirección<"),
    (r">Make sure no space was<", ">Comprueba que no se coló<"),
    (r">picked up at either end<", ">un espacio en los extremos<"),
    (r">③ Check the amount, submit<", ">③ Revisa el importe y envía<"),
    (r">The first transfer stays small<", ">El primer envío es pequeño<"),
    (r">The fee is shown as well<", ">La comisión también aparece<"),
    (r">Binance needs extra care<", ">Binance requiere más cuidado<"),
    (r">The network list has several<", ">La lista de redes tiene varias<"),
    (r">entries, so pick BTC \(Bitcoin\)<", ">entradas: elige BTC (Bitcoin)<"),
    (r">yourself\. Leaving the default<", ">tú mismo. Dejar la opción<"),
    (r">can end in an accident\.<", ">por defecto acaba en un accidente.<"),
    (r">Upbit and Bithumb in Korea support Bitcoin only\.<", ">Upbit y Bithumb en Corea solo admiten Bitcoin.<"),
    # Imagen 3
    (r">Confirming arrival after a small test transfer<", ">Confirmar la llegada tras una prueba pequeña<"),
    (r"On the left, the exchange's withdrawal receipt with three stages: request, block record, waiting for arrival\. On the right, the wallet app showing the deposit notification\.",
     "A la izquierda, el recibo de retirada del exchange con tres etapas: solicitud, registro en bloque y espera de llegada. A la derecha, la app de cartera con el aviso de ingreso."),
    (r">Withdrawal submitted<", ">Retirada enviada<"),
    (r">It cannot be cancelled, but it has not arrived yet<", ">No se puede cancelar, pero aún no ha llegado<"),
    (r">Amount sent<", ">Importe enviado<"),
    (r">Withdrawal fee<", ">Comisión de retirada<"),
    (r">To address<", ">A la dirección<"),
    (r">Request received<", ">Solicitud recibida<"),
    (r">The exchange has sent it<", ">El exchange lo ha enviado<"),
    (r">Being recorded in a block<", ">Registrándose en un bloque<"),
    (r">About once every 10 minutes<", ">Más o menos cada 10 minutos<"),
    (r">Arrival confirmed \(10–30 min\)<", ">Llegada confirmada (10–30 min)<"),
    (r">Exchanges credit after 2–3 confirmations<", ">El exchange abona tras 2–3 confirmaciones<"),
    (r">Wallet app · just now<", ">App de cartera · ahora mismo<"),
    (r">Deposit received<", ">Ingreso recibido<"),
    (r">Balance 0\.0003 BTC · now held by your key<", ">Saldo 0,0003 BTC · ahora bajo tu llave<"),
    (r">2/2 confirmations<", ">2/2 confirmaciones<"),
    (r">Nothing after 30 minutes\?<", ">¿Nada después de 30 minutos?<"),
    (r">Do not send again\. It goes out twice\.<", ">No envíes otra vez. Sale el doble.<"),
    (r">① Check the status in the withdrawal history<", ">① Revisa el estado en el historial de retiradas<"),
    (r">② Check the address was your wallet's<", ">② Comprueba que la dirección era de tu cartera<"),
    (r">③ Contact the exchange's support<", ">③ Escribe al soporte del exchange<"),
    (r">Arrived\? Go to STEP 4<", ">¿Ha llegado? Pasa al PASO 4<"),
    (r">Send the rest to the same address<", ">Envía el resto a la misma dirección<"),
    # Imagen 4
    (r">Writing the seed phrase on paper and keeping it in two places<", ">Escribir la frase semilla en papel y guardarla en dos lugares<"),
    (r"On the left, a sheet with the seed words numbered 1 to 12\. On the right, photographs, messengers and cloud storage are crossed out in red\. Below, a note to keep two sheets in two separate places\.",
     "A la izquierda, una hoja con las palabras numeradas del 1 al 12. A la derecha, fotos, mensajeros y nube tachados en rojo. Abajo, la nota de guardar dos hojas en dos lugares separados."),
    (r">Seed phrase \(12 words\) · example<", ">Frase semilla (12 palabras) · ejemplo<"),
    (r">Write them in the order the wallet showed<", ">Escríbelas en el orden que mostró la cartera<"),
    (r">The words above are only an example\. Yours differ\.<", ">Las palabras de arriba son solo un ejemplo. Las tuyas son distintas.<"),
    (r">Change the order and it will not restore\.<", ">Si cambias el orden, no se restaura.<"),
    (r">Photo<", ">Foto<"),
    (r">Messenger<", ">Mensajería<"),
    (r">Notes &amp; cloud<", ">Notas y nube<"),
    (r">Keep the seed phrase digitally and the coins go with the phone\.<", ">Si la frase queda en digital, las monedas se van con el teléfono.<"),
    (r">Two sheets → two separate places<", ">Dos hojas → dos lugares separados<"),
    (r">Home drawer<", ">Cajón de casa<"),
    (r">Parents' house<", ">Casa de tus padres<"),
    (r">split<", ">repartida<"),
    (r">Last check — practise a restore on a new device<", ">Última revisión: practica una restauración en un dispositivo nuevo<"),
    (r">Wipe the wallet and restore it from the words: if the balance comes back unchanged, the paper is right\.<", ">Reinicia la cartera y restáurala con las palabras: si el saldo vuelve igual, el papel está bien.<"),
    (r">Avoid pasting the words into a desktop screen\. Type them on the device only\.<", ">Evita pegar las palabras en una pantalla de escritorio. Escríbelas solo en el dispositivo.<"),
    (r">Scroll sideways to see the screen larger\.<", ">Desliza en horizontal para ver la pantalla más grande.<"),
    (re.escape('>$750–7,500</button>'), '>$750–7.500</button>'),
]

PAGE = {
    # ---- Portada
    14: """Guía de transferencia""",
    15: """Bitcoin a tu propia cartera en <span class="hl">4 pasos</span>""",
    16: """No hace falta leerlo. <strong>Sigue las imágenes.</strong>
        Una red equivocada y las monedas no vuelven nunca, así que cada paso está dibujado en orden.""",
    17: """<span class="cf-fact"><strong>4</strong> pasos</span>
        <span class="cf-fact">Unos <strong>30 minutos</strong></span>
        <span class="cf-fact">Comisiones <strong>comparadas</strong></span>
        <span class="cf-fact">Datos a <strong>2026.12.14</strong></span>""",
    18: """Enviar esta guía""",
    19: """Enviarla a un amigo""",
    20: """Copiar el enlace de la guía""",
    21: """Compartir en otra app""",
    22: """El botón copia un resumen corto y el enlace. Pégalo en un mensaje.""",
    23: """1 · Copiar la dirección""",
    24: """2 · Comprobar la red""",
    25: """3 · Probar con poco""",
    26: """4 · El resto + frase""",
    27: """Comisiones del exchange""",
    28: """Preguntas""",
    29: """<span class="tg-strip-i">1</span><span><b>La red debe ser Bitcoin (BTC)</b>con otro nombre las monedas se pierden.</span>""",
    30: """<span class="tg-strip-i">2</span><span><b>Prueba con poco</b>envía 10–20 $, confirma que llegan y manda el resto.</span>""",
    31: """<span class="tg-strip-i">3</span><span><b>La frase semilla va en papel</b>nada de foto, mensajería, notas o nube.</span>""",

    # ---- Paso 1
    32: """PASO 1""",
    33: """Copiar la dirección de recepción <span style="color:var(--btc)">bc1q…</span> de tu cartera""",
    34: """Toca Recibir en una cartera como BlueWallet o Ledger Live y aparece tu número de cuenta.""",
    35: None,
    36: """Desliza en horizontal para ver la pantalla más grande.""",
    37: """Dibujado a partir de BlueWallet. Ledger Live muestra la misma dirección en Recibir.""",
    38: """Toca en este orden""",
    39: """<b>1</b><span>Abre la app de la cartera y toca <strong>Recibir</strong>.</span>""",
    40: """<b>2</b><span>Cuando aparezca una dirección que empieza por <strong>bc1q</strong>, toca <strong>Copiar dirección</strong>.</span>""",
    41: """<b>3</b><span>Pégala en la pantalla de retirada del exchange (PASO 2).</span>""",
    42: """<span class="wl-tip-i" aria-hidden="true">💡</span>
              <span>Una dirección que empieza por <b>bc1p también es normal</b>. Ambas son direcciones de bitcoin y la forma nueva (bc1p) suele costar algo menos de comisión.</span>""",
    43: """Solo copiar y pegar""",
    44: """Comparar a ojo los primeros cuatro caracteres (bc1q) y los últimos cuatro""",
    45: """Copiarla a mano""",
    46: """Usar una dirección recibida por mensaje""",

    # ---- Paso 2
    47: """PASO 2""",
    48: """Comprobar que el exchange diga <span style="color:var(--up)">red = Bitcoin (BTC)</span>""",
    49: """Los exchanges coreanos solo ofrecen Bitcoin, lo que es seguro; Binance lista varias y ahí eliges tú.""",
    50: None,
    51: """Desliza en horizontal para ver la pantalla más grande.""",
    52: """Dibujado a partir de las webs de Upbit y Bithumb. Binance lista varias redes, así que lee el aviso rojo.""",
    53: """Toca en este orden""",
    54: """<b>1</b><span>En el exchange, <strong>Depósitos y retiradas → BTC → Retirar</strong>.</span>""",
    55: """<b>2</b><span>Comprueba que la <strong>red sea Bitcoin (BTC)</strong>. Si solo hay una, déjala.</span>""",
    56: """<b>3</b><span>Pega la dirección copiada en el PASO 1 en <strong>Dirección de recepción</strong>.</span>""",
    57: """<b>4</b><span>Introduce el importe y toca <strong>Enviar retirada</strong>.</span>""",
    58: """<span class="wl-warn-i" aria-hidden="true">⚠</span>
              <span><b>Otra red y las monedas se pierden.</b> BEP-20 (BSC), ERC-20 (ETH) y Lightning son sistemas distintos, no bitcoin. Las monedas no llegan a tu dirección y ningún exchange puede devolverlas.</span>""",
    59: """<span class="wl-warn-i" aria-hidden="true">🏦</span>
              <span><b>En un exchange coreano, más de ₩1.000.000 (unos 750 $) a una cartera personal puede quedar bloqueado.</b> Por la travel rule, Upbit solo envía a <b>carteras personales registradas</b>, y las carteras que se pueden registrar son limitadas (páginas de soporte consultadas el 2026-12-14). Divide un importe grande o pregunta antes al soporte. Los detalles están en la <a href="#fees">comparativa de comisiones y políticas</a>.</span>""",

    # ---- Paso 3
    60: """PASO 3""",
    61: """Enviar primero un <span style="color:var(--btc)">importe pequeño</span> y confirmar que llega""",
    62: """Antes del total, envía 10–20 $ (con un exchange coreano, ₩30.000–50.000 es más realista).""",
    63: None,
    64: """Desliza en horizontal para ver la pantalla más grande.""",
    65: """Los exchanges suelen abonar el ingreso tras 2–3 confirmaciones. Hasta entonces el saldo puede aparecer a cero.""",
    66: """Compruébalo en este orden""",
    67: """<b>1</b><span>Solicita la retirada de un <strong>importe pequeño</strong>, no de todo.</span>""",
    68: """<b>2</b><span>Abre la cartera y mira <strong>si aparece el ingreso</strong> (10–30 minutos).</span>""",
    69: """<b>3</b><span>Cuando llegue, envía el resto a <strong>la misma dirección</strong>.</span>""",
    70: """<span class="wl-tip-i" aria-hidden="true">💸</span>
              <span><b>Un exchange coreano cobra una comisión fija</b>, así que enviar ₩20.000 cuesta igualmente ₩13.000. Por eso muchos hacen la prueba con ₩30.000–50.000.</span>""",
    71: """<span class="wl-warn-i" aria-hidden="true">🔁</span>
              <span><b>Partir el total en dos paga la comisión dos veces</b> (0,0002 BTC × 2 ≈ 20 $). Si la comisión duele, sube un poco el importe de la prueba.</span>""",

    # ---- Paso 4
    72: """PASO 4""",
    73: """Enviar el resto y escribir la <span style="color:var(--btc)">frase semilla</span> en papel""",
    74: """Las 12–24 palabras semilla son la única llave de repuesto de tus activos.""",
    75: None,
    76: """Desliza en horizontal para ver la pantalla más grande.""",
    77: """Escríbela a mano y guárdala en dos lugares. Fotos, mensajeros, notas y nube quedan fuera.""",
    78: """Hazlo en este orden""",
    79: """<b>1</b><span>Envía el importe restante a <strong>la misma dirección</strong> del PASO 3.</span>""",
    80: """<b>2</b><span>Escribe las <strong>12–24 palabras</strong> que muestra la cartera en papel, en orden.</span>""",
    81: """<b>3</b><span>Guarda una hoja en casa y otra fuera (casa de un familiar, una caja de seguridad).</span>""",
    82: """<span class="wl-warn-i" aria-hidden="true">📵</span>
              <span><b>Sin foto, sin mensajeros, sin notas, sin nube.</b> La frase semilla no es una contraseña: es la llave misma.</span>""",
    83: """<span class="wl-warn-i" aria-hidden="true">🚫</span>
              <span><b>Quien te pida la frase semilla es un estafador, 100 %.</b> Ningún fabricante, exchange ni policía la pide.</span>""",

    # ---- Comisiones
    84: """Comparativa de exchanges""",
    85: """Comisiones de retirada y dificultad, diciembre de 2026""",
    86: """Lo que cuesta sacar monedas del exchange hacia tu propia cartera y dónde tropieza quien empieza.""",
    87: """La pantalla previa al envío es la definitiva""",
    88: """<span class="badge">Upbit 0,0002 BTC</span>
        <span class="badge">Bithumb 0,0002 BTC</span>
        <span class="badge">Binance 0,00002 BTC</span>
        <span class="badge badge-up">La comisión de red va aparte</span>""",
    89: """Exchange""",
    90: """Comisión de retirada BTC""",
    91: """En dólares (aprox.)""",
    92: """Elección de red""",
    93: """Ingreso en wones""",
    94: """Dificultad para principiantes""",
    95: """Qué conviene saber""",
    96: """Upbit (Corea)""",
    97: """0,0002 BTC""",
    98: """<strong>solo Bitcoin</strong>""",
    99: """Sí (KRW)""",
    100: """<span class="badge badge-up">Fácil</span>""",
    101: """Menos de ₩1.000.000 (≈ 750 $) tras registrar la dirección; desde ₩1.000.000 a una cartera personal solo con <strong>carteras registradas</strong>""",
    102: """Bithumb (Corea)""",
    103: """0,0002 BTC""",
    104: """<strong>solo Bitcoin</strong>""",
    105: """Sí (KRW)""",
    106: """<span class="badge badge-up">Fácil</span>""",
    107: """La retirada mínima figura en 0,001 BTC (≈ 50 $), así que una prueba pequeña puede ser difícil""",
    108: """Binance""",
    109: """0,00002 BTC""",
    110: """<strong style="color:var(--down)">varias</strong> (BTC · BSC · ETH · Lightning)""",
    111: """<strong style="color:var(--down)">no</strong> admite wones""",
    112: """<span class="badge badge-down">Requiere cuidado</span>""",
    113: """La más barata, pero <strong>elige BTC (Bitcoin) tú mismo</strong>. Otra red por defecto hace perder las monedas""",
    114: """<b>10 $ frente a 1 $</b> <span>Los mismos 0,0002 frente a 0,00002 BTC</span> <em>Los exchanges coreanos cobran 0,0002 BTC fijos, así que diez envíos cuestan unos 100 $.</em>""",
    115: """<b>La comisión de red va aparte</b> <span>Cuando envías tú desde una cartera</span> <em>El 2026-12-14 la comisión recomendada era 1 sat/vB, unos 0,10–0,20 $ por transferencia normal.</em>""",
    116: """<b>Gratis entre miembros de Upbit</b> <span>La función de «retirada directa»</span> <em>Pero mover a tu propia cartera es una retirada normal y la comisión se aplica.</em>""",
    117: """<span class="wl-warn-i" aria-hidden="true">🏦</span>
        <span>
          <b>Si el destino es un exchange coreano, revisa antes su política de carteras personales.</b>
          Las páginas de soporte de Upbit (consultadas el 2026-12-14) indican que una retirada a cartera personal de ₩1.000.000 o más solo es posible a una <b>cartera registrada en Upbit</b>, que las carteras registrables se limitan a MetaMask, Kaia, Phantom, Polkadot y Kepler, y que <b>no se admite registrar una cartera física.</b>
          Para llevar una cantidad grande de bitcoin a tu propia cartera, lee primero el aviso de la pantalla de retirada y, si te bloquea, escribe al soporte (1588-5682) o divide el importe.
        </span>""",
    118: """<span class="wl-tip-i" aria-hidden="true">📌</span>
        <span>
          <b>La norma está cambiando.</b> En agosto de 2026 se aprobó una modificación del reglamento de la ley coreana sobre información financiera específica que elimina el umbral de ₩1.000.000 de la travel rule y lo extiende a todas las transferencias. Hasta que entre en vigor se aplica el umbral de ₩1.000.000, pero revisa el aviso del exchange antes de mover monedas.
        </span>""",
    119: """Las comisiones siguen la tabla pública de Upbit (2026-12-13 06:00, BTC 0,0002, mínimo 0,00001 BTC), los avisos de los exchanges y el valor que muestra la pantalla de retirada de Binance.
        Las cifras en dólares usan bitcoin a ₩64.570.000 (cierre de Bithumb, 2026-12-14 00:20) y ₩1.325 por dólar. Las comisiones, los mínimos y las políticas cambian sin aviso, así que <strong>el valor de la pantalla justo antes de enviar es el definitivo</strong>.""",

    # ---- FAQ
    120: """Preguntas frecuentes""",
    121: """Donde se atascan las transferencias""",
    122: """<span class="wb-q-no">01</span>
            <span class="wb-q-text">
              <strong>El exchange dice que las retiradas están bloqueadas. ¿Por qué?</strong>
              <span class="wb-q-lead">Casi siempre una de tres: verificación en dos canales, dirección sin registrar o el umbral de ₩1.000.000.</span>
            </span>""",
    123: """<strong>① Verificación en dos canales.</strong> Sin ella solo puedes retirar desde la web de escritorio. Configúrala antes en la app.""",
    124: """<strong>② Una dirección de retirada sin registrar.</strong> Una dirección no registrada queda bloqueada incluso por debajo de ₩1.000.000. Registra la dirección de tu cartera en «gestión de direcciones de retirada» del exchange.""",
    125: """<strong>③ Retiradas a cartera personal de ₩1.000.000 o más</strong> solo se permiten a una cartera registrada en el exchange. Si el exchange no puede registrar una cartera personal de bitcoin, divide el importe o pregunta al soporte.""",
    126: """<span class="wb-q-no">02</span>
            <span class="wb-q-text">
              <strong>La comisión de 10 $ duele. ¿Hay forma más barata?</strong>
              <span class="wb-q-lead">Enviar menos veces es el ahorro más seguro.</span>
            </span>""",
    127: """<strong>La comisión del exchange es fija</strong>, así que salen 0,0002 BTC igual con 50 $ que con 5.000 $.""",
    128: """<strong>Enviar importes pequeños varias veces pierde dinero.</strong> Júntalos en un solo envío y haz la prueba una sola vez.""",
    129: """<strong>Binance cobra 0,00002 BTC</strong>, mucho menos, pero no admite ingresos en wones y debes elegir la red tú mismo. Para el primer envío, un exchange nacional es más seguro.""",
    130: """<span class="wb-q-no">03</span>
            <span class="wb-q-text">
              <strong>Elegí la red equivocada. ¿Puedo recuperarlo?</strong>
              <span class="wb-q-lead">Casi nunca. Por eso el PASO 2 es el corazón de esta guía.</span>
            </span>""",
    131: """<strong>Las monedas enviadas por otra red no llegan a tu dirección.</strong> Una cartera de bitcoin solo lee los registros de la red Bitcoin.""",
    132: """<strong>Si el receptor es un exchange que admite la misma red</strong>, ese exchange a veces puede ayudar a recuperarlas. Enviadas a una cartera personal o a un exchange que no la admite, es prácticamente el final.""",
    133: """<strong>Una mirada más antes de enviar</strong>: lee el campo de la red con tus propios ojos y comprueba que diga <strong>Bitcoin (BTC)</strong>.""",
    134: """<span class="wb-q-no">04</span>
            <span class="wb-q-text">
              <strong>¿Puedo dar mi dirección de cartera a otra persona?</strong>
              <span class="wb-q-lead">Una dirección de recepción, sí. La frase semilla, nunca.</span>
            </span>""",
    135: """<strong>Una dirección bc1q… es un número de cuenta.</strong> Quien la conoce puede enviarte, pero no sacar tus monedas, así que sirve para propinas o liquidaciones.""",
    136: """<strong>La frase semilla es contraseña y llave a la vez.</strong> Quien la vea puede llevarse todo.""",
    137: """Cuando des la dirección, di también que <strong>la red debe ser Bitcoin</strong>. Enviado por otra red, no llega nada.""",

    # ---- Cierre
    138: """<a class="btn btn-primary" href="/en/wallets.html">Comparar los 3 tipos de cartera y elegir en 10 s →</a>
        <a class="btn" href="/en/wallets.html#move">Solo el resumen de 4 pasos →</a>""",
    139: """Enviar el enlace""",
    140: """Copiar resumen + enlace""",
    141: """Copiar el enlace de la guía""",
    142: """Compartir en otra app""",
    143: """También te puede interesar""",
    144: """<a class="related-item" href="/en/wallets.html"><span>HERRAMIENTA</span><strong>Comparativa de carteras de Bitcoin — tres tipos y una elección en 10 segundos</strong></a>
          <a class="related-item" href="/en/why-bitcoin.html"><span>Introducción</span><strong>Por qué existe Bitcoin — cómo funciona en 3 minutos</strong></a>
          <a class="related-item" href="/en/guides/crypto-tax-22-percent-guide.html"><span>GUÍA</span><strong>El impuesto coreano del 22 % a los criptoactivos — cuándo y cuánto</strong></a>""",
    145: """<strong>Aviso de inversión</strong> — Esta página es informativa y no recomienda ningún exchange, cartera ni activo.
      Las comisiones, políticas y retiradas mínimas son las de la fecha de referencia (2026.12.14), pueden cambiar y la pantalla de cada exchange tiene prioridad.
      Comprobar la dirección y la red, y gestionar tus llaves, es responsabilidad tuya.
      <a href="/en/about.html#disclaimer">Aviso completo</a>""",
    164: """<span>Datos: tablas públicas de Upbit y Bithumb · pantalla de retirada de Binance · mempool.space</span>""",
}
