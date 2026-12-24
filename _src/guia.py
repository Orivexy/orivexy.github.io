"""Installation guide: odoo-sh/index.html (Spanish) and odoo-sh/en/index.html (English).
Run through build.py. The facts come from the README and the manifest of the module on sale."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://orivexy.github.io/"
APPS = "https://apps.odoo.com/apps/modules/18.0/orivexy_payments"
MAIL = "ericmunizgeneb@gmail.com"
TIMES = [(0, "00:00"), (51, "00:51"), (139, "02:19"), (211, "03:31"), (263, "04:23"), (412, "06:52")]

ES = {
    "lang": "es", "path": "odoo-sh/", "up": "../", "here": "", "home": "../es/", "locale": "es_ES",
    "title": "Instalar ORIVEXY Verify en Odoo · Vídeo y guía",
    "desc": "Guía paso a paso para instalar ORIVEXY Verify en Odoo.sh o en tu servidor: módulo, permisos, "
            "certificados y primer pago con dos firmas.",
    "h1": "Instalar ORIVEXY Verify",
    "sub": "En Odoo.sh o en tu propio servidor, de la descarga al primer pago firmado. Con vídeo.",
    "other": ("en/", "en", "Read in English"),
    "note": "<strong>Qué enseña el vídeo:</strong> está grabado con una versión anterior en Odoo 18. Los pasos de "
            "instalación son los mismos; las pantallas han cambiado, así que para el uso sigue la guía escrita.",
    "ch": "Capítulos:", "chapters": ["Introducción", "Preparación", "Instalación", "Configuración", "Demostración",
                                      "Comprobación"],
    "dl": "Descargar el vídeo (MP4)", "subs": "Subtítulos:", "buy": "Comprar en Odoo Apps",
    "legal": ("Privacidad", "Condiciones"),
    "body": f"""
<h2>1. Antes de empezar</h2>
<table><tbody>
<tr><th scope="row">Odoo</th><td>16, 17, 18, 19 o 20, en Odoo.sh o en servidor propio. Vale Community: instala Facturación, que es gratuita.</td></tr>
<tr><th scope="row">No vale para</th><td>Odoo Online (odoo.com): no admite módulos propios.</td></tr>
<tr><th scope="row">Librerías</th><td>Ninguna que instalar: van dentro del módulo.</td></tr>
<tr><th scope="row">Documentos escaneados</th><td>Necesitan Tesseract (OCR) en el servidor. Sin él, usa el PDF con texto o escribe los datos de la imagen al subirla.</td></tr>
</tbody></table>
<p>Pruébalo siempre primero en una base de datos de pruebas. El módulo está probado en Odoo Community 16 a 20 en un
entorno que imita Odoo.sh; aún no en un proyecto real de Odoo.sh.</p>

<h2>2. Instalación en Odoo.sh</h2>
<ol>
<li>Compra ORIVEXY Verify en <a href="{APPS}">Odoo Apps</a>, en la versión de Odoo de tu proyecto, y descarga el ZIP. Dentro hay una carpeta: <code>orivexy_payments</code>.</li>
<li>Crea una rama de pruebas en el repositorio de GitHub de tu proyecto y copia la carpeta en la raíz.
<pre><code>git checkout -b orivexy-staging
cp -r ~/Descargas/orivexy_payments .
git add orivexy_payments
git commit -m "ORIVEXY Verify"
git push -u origin orivexy-staging</code></pre></li>
<li>En Odoo.sh, pestaña <em>Branches</em>, arrastra la rama a <em>Staging</em> y espera a que el build esté en verde.</li>
<li>Entra con <em>Connect</em> y activa el modo desarrollador en <em>Ajustes</em>.</li>
<li><em>Aplicaciones</em> › <em>Actualizar lista de aplicaciones</em>, busca «ORIVEXY» y pulsa <em>Activar</em>.</li>
<li>Cuando todo esté bien, fusiona la rama en producción y repite allí los pasos 4 y 5: Odoo.sh no instala módulos nuevos por su cuenta.</li>
</ol>

<h2>3. Instalación en tu servidor</h2>
<ol>
<li>Copia la carpeta <code>orivexy_payments</code> en una ruta de <code>addons_path</code>.</li>
<li>Reinicia Odoo.</li>
<li>Con el modo desarrollador activo: <em>Aplicaciones</em> › <em>Actualizar lista de aplicaciones</em>, busca «ORIVEXY» y pulsa <em>Activar</em>.</li>
</ol>

<h2>4. Primera configuración</h2>
<h3>Quién hace qué</h3>
<p>Los permisos se dan en <em>Ajustes › Usuarios y compañías › Usuarios</em>, en el apartado ORIVEXY Verify de cada usuario. Una persona puede tener varios.</p>
<table><thead><tr><th>Permiso</th><th>Para qué</th></tr></thead><tbody>
<tr><td>Contable</td><td>Trabaja con los tickets y las transferencias.</td></tr>
<tr><td>Validador</td><td>Revisa los casos dudosos y valida o rechaza.</td></tr>
<tr><td>Primer y segundo firmante</td><td>Autorizan el pago. Nunca firma dos veces la misma persona.</td></tr>
<tr><td>Auditor</td><td>Consulta. No firma.</td></tr>
<tr><td>Administrador</td><td>Gestiona los usuarios y lo ve todo.</td></tr>
</tbody></table>
<h3>Los certificados del banco</h3>
<p>En <em>ORIVEXY Verify › Certificados</em>, sube el certificado de titularidad de cada proveedor, en PDF o Excel. Es
el documento con el que se compara cada pago: sin él, el resultado será «sin certificado».</p>
<h3>Solicitudes por correo (opcional)</h3>
<p>En <em>Configuración › Solicitudes por correo</em> puedes usar el alias de Odoo o conectar un buzón de Gmail,
Outlook o IMAP. Cada correo se convierte en un ticket con sus adjuntos.</p>

<h2>5. Tu primer pago</h2>
<ol>
<li>Crea un ticket y añade la factura: PDF, imagen, Word, Excel, CSV, TXT, JSON o XML SEPA, hasta 25 MB por archivo.</li>
<li>Pulsa <strong>Validar</strong>. La cuenta de la factura se compara con el certificado de ese proveedor.</li>
<li>Si coincide, el primer firmante pulsa <strong>Firmar</strong> y el segundo lo encuentra en <em>Pendientes de mi firma</em>.</li>
<li>Con las dos firmas, el ticket queda autorizado: haz el pago en tu banco.</li>
</ol>
<p>Si algo cambia después de una firma, la firma se anula y se pide otra vez.</p>
<table><thead><tr><th>Respuesta</th><th>Qué significa</th><th>Qué hacer</th></tr></thead><tbody>
<tr><td><strong>Coincide</strong></td><td>La cuenta es la del certificado del proveedor</td><td>Pide las firmas</td></tr>
<tr><td><strong>No coincide</strong></td><td>La cuenta no está en ningún certificado de ese proveedor</td><td>No pagues: llama al proveedor</td></tr>
<tr><td><strong>Sin certificado</strong></td><td>El proveedor aún no tiene certificado</td><td>Súbelo y valida otra vez</td></tr>
<tr><td><strong>No se puede leer</strong></td><td>No se ha encontrado un IBAN en el documento</td><td>Sube un archivo más claro</td></tr>
<tr><td><strong>Revisión manual</strong></td><td>No se puede decidir de forma automática</td><td>Lo revisa un validador</td></tr>
<tr><td><strong>No es una factura</strong></td><td>Es un contrato, un presupuesto o un albarán</td><td>Añade la factura</td></tr>
</tbody></table>

<h2>6. Actualizar</h2>
<ol>
<li>Descarga el ZIP nuevo de Odoo Apps y sustituye la carpeta <code>orivexy_payments</code> entera.</li>
<li>Haz push a la rama de pruebas, o reinicia Odoo si es tu servidor.</li>
<li><em>Aplicaciones</em> › ORIVEXY Verify › menú ⋮ › <strong>Actualizar</strong>. Compruébalo y repite en producción.</li>
</ol>

<h2>7. Desinstalar</h2>
<p>Desde <em>Aplicaciones</em> › ORIVEXY Verify › menú ⋮ › <strong>Desinstalar</strong>. Se borran los datos del módulo:
haz antes una copia de la base de datos. Los menús Calendario y Actividades de Odoo, ocultos mientras está instalado,
vuelven a aparecer.</p>

<h2>8. Si algo falla</h2>
<table><thead><tr><th>Problema</th><th>Solución</th></tr></thead><tbody>
<tr><td>No aparece en <em>Aplicaciones</em></td><td>Comprueba que la carpeta está en la raíz de la rama o en <code>addons_path</code>, y pulsa <em>Actualizar lista de aplicaciones</em>.</td></tr>
<tr><td>El build falla</td><td>Abre los logs. Lo habitual es que la carpeta esté incompleta: cópiala entera, incluida <code>vendor</code>.</td></tr>
<tr><td>Un usuario no ve ORIVEXY Verify o un ticket</td><td>Revisa sus permisos y que tenga acceso a esa empresa.</td></tr>
<tr><td>Un documento escaneado no se lee</td><td>Falta Tesseract en el servidor. Usa el PDF con texto.</td></tr>
</tbody></table>

<h2>9. Tus datos y los límites</h2>
<p>Los tickets, las facturas, los certificados y las firmas se quedan en tu Odoo, y no se envía nada a ORIVEXY. Si
conectas un buzón, tu Odoo se conecta a ese proveedor de correo.</p>
<p>ORIVEXY Verify compara tus pagos con los certificados que subes. No consulta al banco ni demuestra que un certificado
sea auténtico, y su firma es un registro de autorización, no una firma electrónica cualificada.</p>

<h2>10. Ayuda</h2>
<p>Escribe a <a href="mailto:{MAIL}?subject=Ayuda%20con%20ORIVEXY%20Verify">{MAIL}</a> con tu versión de Odoo y una
captura del error. Te responde quien ha hecho el módulo. No envíes certificados ni facturas reales.</p>""",
}

EN = {
    "lang": "en", "path": "odoo-sh/en/", "up": "../../", "here": "../", "home": "../../", "locale": "en_GB",
    "title": "Install ORIVEXY Verify in Odoo · Video and guide",
    "desc": "Step-by-step guide to install ORIVEXY Verify on Odoo.sh or your own server: module, roles, bank "
            "certificates and a first payment with two signatures.",
    "h1": "Install ORIVEXY Verify",
    "sub": "On Odoo.sh or your own server, from the download to the first signed payment. With video.",
    "other": ("../", "es", "Leer en español"),
    "note": "<strong>About the video:</strong> it is in Spanish, with English subtitles, and was recorded with an "
            "earlier version on Odoo 18. The installation steps are the same; the screens have changed, so follow the "
            "written guide to use the module.",
    "ch": "Chapters:", "chapters": ["Introduction", "Preparation", "Installation", "Configuration", "Demonstration",
                                     "Check"],
    "dl": "Download the video (MP4)", "subs": "Subtitles:", "buy": "Buy on Odoo Apps",
    "legal": ("Privacy", "Terms"),
    "body": f"""
<h2>1. Before you start</h2>
<table><tbody>
<tr><th scope="row">Odoo</th><td>16, 17, 18, 19 or 20, on Odoo.sh or self-hosted. Community is enough: it installs Odoo Invoicing, which is free.</td></tr>
<tr><th scope="row">Not for</th><td>Odoo Online (odoo.com): it does not accept custom modules.</td></tr>
<tr><th scope="row">Libraries</th><td>Nothing to install: they are inside the module.</td></tr>
<tr><th scope="row">Scanned documents</th><td>They need Tesseract (OCR) on the server. Without it, use the PDF with text, or type the data of the image when you upload it.</td></tr>
</tbody></table>
<p>Always try it first in a test database. The module is tested on Odoo Community 16 to 20 in an environment that
imitates Odoo.sh; not yet in a real Odoo.sh project.</p>

<h2>2. Install on Odoo.sh</h2>
<ol>
<li>Buy ORIVEXY Verify on <a href="{APPS}">Odoo Apps</a>, in the Odoo version of your project, and download the ZIP. It holds one folder: <code>orivexy_payments</code>.</li>
<li>Create a test branch in the GitHub repository of your project and copy the folder to its root.
<pre><code>git checkout -b orivexy-staging
cp -r ~/Downloads/orivexy_payments .
git add orivexy_payments
git commit -m "ORIVEXY Verify"
git push -u origin orivexy-staging</code></pre></li>
<li>In Odoo.sh, <em>Branches</em> tab, drag the branch to <em>Staging</em> and wait for a green build.</li>
<li>Press <em>Connect</em> and turn on developer mode in <em>Settings</em>.</li>
<li><em>Apps</em> › <em>Update Apps List</em>, search “ORIVEXY” and press <em>Activate</em>.</li>
<li>When everything works, merge the branch into production and repeat steps 4 and 5 there: Odoo.sh does not install new modules by itself.</li>
</ol>

<h2>3. Install on your own server</h2>
<ol>
<li>Copy the folder <code>orivexy_payments</code> to a path of your <code>addons_path</code>.</li>
<li>Restart Odoo.</li>
<li>In developer mode: <em>Apps</em> › <em>Update Apps List</em>, search “ORIVEXY” and press <em>Activate</em>.</li>
</ol>

<h2>4. First settings</h2>
<h3>Who does what</h3>
<p>Give the roles in <em>Settings › Users &amp; Companies › Users</em>, in the ORIVEXY Verify section of each user. One person can have several.</p>
<table><thead><tr><th>Role</th><th>What it is for</th></tr></thead><tbody>
<tr><td>Accountant</td><td>Works with the tickets and the transfers.</td></tr>
<tr><td>Validator</td><td>Reviews the doubtful cases and validates or rejects.</td></tr>
<tr><td>First and second signer</td><td>Authorise the payment. The same person never signs twice.</td></tr>
<tr><td>Auditor</td><td>Read-only. Never signs.</td></tr>
<tr><td>Administrator</td><td>Manages the users and sees everything.</td></tr>
</tbody></table>
<h3>The bank certificates</h3>
<p>In <em>ORIVEXY Verify › Certificates</em>, upload the bank ownership certificate of each supplier, in PDF or Excel.
Every payment is compared with it: without one, the answer will be “no certificate”.</p>
<h3>Requests by email (optional)</h3>
<p>In <em>Configuration › Requests by e-mail</em> you can use the alias of Odoo or connect a Gmail, Outlook or IMAP
mailbox. Each email becomes a ticket with its attachments.</p>

<h2>5. Your first payment</h2>
<ol>
<li>Create a ticket and add the invoice: PDF, image, Word, Excel, CSV, TXT, JSON or SEPA XML, up to 25 MB per file.</li>
<li>Press <strong>Validate</strong>. The account of the invoice is compared with the certificate of that supplier.</li>
<li>If it matches, the first signer presses <strong>Sign</strong> and the second one finds it in <em>Pending my signature</em>.</li>
<li>With both signatures, the ticket is authorised: make the payment in your bank.</li>
</ol>
<p>If anything changes after a signature, that signature is voided and asked for again.</p>
<table><thead><tr><th>Answer</th><th>What it means</th><th>What to do</th></tr></thead><tbody>
<tr><td><strong>Matches</strong></td><td>The account is the one in the supplier's certificate</td><td>Ask for the signatures</td></tr>
<tr><td><strong>Does not match</strong></td><td>The account is in no certificate of that supplier</td><td>Do not pay: call the supplier</td></tr>
<tr><td><strong>No certificate</strong></td><td>The supplier has no certificate yet</td><td>Upload it and validate again</td></tr>
<tr><td><strong>Not readable</strong></td><td>No IBAN was found in the document</td><td>Upload a clearer file</td></tr>
<tr><td><strong>Manual review</strong></td><td>It cannot be decided automatically</td><td>A validator checks it</td></tr>
<tr><td><strong>Not an invoice</strong></td><td>It is a contract, a quote or a delivery note</td><td>Add the invoice</td></tr>
</tbody></table>

<h2>6. Update</h2>
<ol>
<li>Download the new ZIP from Odoo Apps and replace the whole <code>orivexy_payments</code> folder.</li>
<li>Push to the test branch, or restart Odoo on your own server.</li>
<li><em>Apps</em> › ORIVEXY Verify › ⋮ menu › <strong>Upgrade</strong>. Check it and repeat in production.</li>
</ol>

<h2>7. Uninstall</h2>
<p>From <em>Apps</em> › ORIVEXY Verify › ⋮ menu › <strong>Uninstall</strong>. The data of the module is deleted: back up
the database first. Odoo's Calendar and Activities menus, hidden while it is installed, come back.</p>

<h2>8. If something fails</h2>
<table><thead><tr><th>Problem</th><th>Solution</th></tr></thead><tbody>
<tr><td>It is not in <em>Apps</em></td><td>Check that the folder is in the root of the branch or in <code>addons_path</code>, and press <em>Update Apps List</em>.</td></tr>
<tr><td>The build fails</td><td>Open the logs. Usually the folder is incomplete: copy all of it, <code>vendor</code> included.</td></tr>
<tr><td>A user cannot see ORIVEXY Verify or a ticket</td><td>Check their roles and that they have access to that company.</td></tr>
<tr><td>A scanned document is not read</td><td>Tesseract is missing on the server. Use the PDF with text.</td></tr>
</tbody></table>

<h2>9. Your data and the limits</h2>
<p>Tickets, invoices, certificates and signatures stay in your Odoo, and nothing is sent to ORIVEXY. If you connect a
mailbox, your Odoo connects to that mail provider.</p>
<p>ORIVEXY Verify compares your payments with the certificates you upload. It does not query the bank or prove that a
certificate is authentic, and its signature is an authorisation record, not a qualified electronic signature.</p>

<h2>10. Help</h2>
<p>Write to <a href="mailto:{MAIL}?subject=Help%20with%20ORIVEXY%20Verify">{MAIL}</a> with your Odoo version and a
screenshot of the error. The person who answers is the one who wrote the module. Do not send real certificates or invoices.</p>""",
}


def build():
    css = (ROOT / "_src" / "guia.css").read_text(encoding="utf-8")
    for G in (ES, EN):
        h, lang = G["here"], G["lang"]
        chapters = "".join(
            f'<button type="button" data-t="{s}">{t} · {i}. {n}</button>'
            for i, ((s, t), n) in enumerate(zip(TIMES, G["chapters"]), 1))
        tracks = "".join(
            f'<track kind="subtitles" srclang="{c}" label="{n}" src="{h}odoo-sh-installation{x}.vtt"{" default" if c == lang else ""}>'
            for c, n, x in (("es", "Español", ""), ("ca", "Català", ".ca"), ("en", "English", ".en")))
        url = SITE + G["path"]
        # every section heading gets an anchor, so support can link to one step
        body = re.sub(r"<h2>(\d+)\.", r'<h2 id="s\1">\1.', G["body"])
        page = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{G['title']}</title>
<meta name="description" content="{G['desc']}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{SITE}odoo-sh/">
<link rel="alternate" hreflang="en" href="{SITE}odoo-sh/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}odoo-sh/en/">
<meta property="og:type" content="article">
<meta property="og:locale" content="{G['locale']}">
<meta property="og:title" content="{G['title']}">
<meta property="og:description" content="{G['desc']}">
<meta property="og:image" content="{SITE}odoo-sh/miniatura.jpg">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f2747">
<link rel="icon" href="{G['up']}img/web-simbolo.svg" type="image/svg+xml">
<style>
{css}</style>
</head>
<body>
<header><div class="ancho">
  <div class="top"><a class="marca" href="{G['home']}"><img src="{G['up']}img/web-simbolo.svg" width="36" height="36" alt=""> ORIVEXY Verify</a>
  <a class="idioma" href="{G['other'][0]}" lang="{G['other'][1]}" hreflang="{G['other'][1]}">{G['other'][2]}</a></div>
  <h1>{G['h1']}</h1>
  <p>{G['sub']}</p>
</div></header>
<div class="ancho">
  <div class="video"><video controls preload="none" width="1280" height="720" poster="{h}miniatura.jpg">
    <source src="{h}odoo-sh-installation.mp4" type="video/mp4">{tracks}
  </video></div>
  <p class="aviso">{G['note']}</p>
  <div class="capitulos"><b>{G['ch']}</b>{chapters}</div>
  <div class="descargas"><a class="comprar" href="{APPS}">{G['buy']}</a><a href="{h}odoo-sh-installation.mp4" download>{G['dl']}</a>
    <span>{G['subs']} <a href="{h}odoo-sh-installation.srt" download lang="es">Español</a> <a href="{h}odoo-sh-installation.ca.srt" download lang="ca">Català</a> <a href="{h}odoo-sh-installation.en.srt" download lang="en">English</a></span></div>
</div>
<main class="ancho" id="guia">{body}
</main>
<footer class="ancho">ORIVEXY Verify · <a href="{G['up']}privacy.html">{G['legal'][0]}</a> · <a href="{G['up']}terms.html">{G['legal'][1]}</a></footer>
<script>
document.querySelectorAll('[data-t]').forEach(function (b) {{
  b.addEventListener('click', function () {{
    var v = document.querySelector('video'), t = +b.dataset.t;
    if (v.readyState) v.currentTime = t;
    else v.addEventListener('loadedmetadata', function () {{ v.currentTime = t; }}, {{ once: true }});
    v.play();
    v.scrollIntoView({{ block: 'center' }});
  }});
}});
</script>
</body>
</html>
"""
        dest = ROOT / G["path"] / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8", newline="\n")
        print("ok", dest.relative_to(ROOT))
