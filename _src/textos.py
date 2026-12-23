"""Texts of the landing page in English, Spanish and Catalan (2026-12-23). All data is fictitious: every
IBAN has valid IBAN check digits but an impossible Spanish bank code (7031) and wrong account check digits, so it
cannot belong to a real account. They are the same accounts the screenshots in img/v2 show."""

MAIL = "ericmunizgeneb@gmail.com"
APPS = "https://apps.odoo.com/apps/modules/{v}/orivexy_payments"
LINKS = {"GUIDE": "https://orivexy.github.io/odoo-sh/", "LINKEDIN": "https://www.linkedin.com/in/ericmuniz/", "GITHUB": "https://github.com/Orivexy",
         "REFUND": "https://apps.odoo.com/apps/sales-conditions#refund-policy"}

IB = {
    "doc": "ES04 7031 0203 4350 0060 0073",    # Talleres Brisa's "new account" in the email / invoice
    "cert": "ES37 7031 0202 0910 0020 0042",   # the account in Talleres Brisa's bank certificate
}

EN = {
    "action_short": "Buy now",
    "lang": "en", "path": "", "base": "", "og_locale": "en_GB", "img": "en",
    "title": "ORIVEXY Verify · Check every supplier payment in Odoo before you pay",
    "desc": "Odoo module for supplier payments: each payment is a ticket, its IBAN is checked against the bank's "
            "ownership certificate, two people sign and only then the SEPA file is made. Odoo 16–20, self-hosted or "
            "Odoo.sh. €449.99, once per Odoo version.",
    "action": "Buy on Odoo Apps",
    "hero": ["PAY THE", "RIGHT PERSON"],
    "hero_key": "Check every supplier's IBAN in Odoo before you pay.",
    "hero_sub": "ORIVEXY Verify compares each payment with the certificate issued by the supplier's bank and needs two signatures before the SEPA file exists. €449.99, once per Odoo version.",
    "demo": "Ask for a demo", "demo_subject": "ORIVEXY Verify demo",
    "hero_alt": "The validator inside an Odoo ticket: the account in the invoice is not the one in the bank "
                "certificate. Fictitious data.",
    # Section 1: one control, blown up
    "ctl_label": "Document attached to the ticket",
    "ctl": [
        ("email", "“New account” email", "It does not match.", "IBAN does not match",
         "The email asks you to pay ES04 7031 0203 4350 0060 0073; Talleres Brisa's certificate says "
         "ES37 7031 0202 0910 0020 0042. The ticket turns red and nobody can sign it."),
        ("invoice", "Invoice", "It matches.", "IBAN matches",
         "The account on the invoice is the one in Suministros Nimbo's bank certificate, in the same holder's "
         "name. The ticket can go to signatures."),
        ("shot", "Screenshot", "A person checks it.", "Manual review",
         "The account in the screenshot matches, but a picture is never proof on its own: somebody looks at it "
         "before the first signature."),
        ("new", "New supplier", "No certificate yet.", "No certificate",
         "Distribuciones Ocaso has no bank certificate in Odoo. Nothing is marked correct until one is uploaded."),
    ],
    # Section 2: drag through the stages
    "how_label": "The four steps of a payment",
    "how": [
        ("Ticket", "First, one ticket per payment",
         "A Payments or a Personal ticket, by hand or from an email. The requester attaches the bank file, a "
         "screenshot or the invoice; its Total is the sum of the documents. Without a document there are no "
         "signatures.", "tablero", "The ticket board in Odoo, with fictitious payments"),
        ("Validator", "Then, the document meets the certificate",
         "Its IBAN is compared with the certificate of the same company and supplier, character by character. A "
         "different account shows in red.", "validador",
         "The validator tab of a ticket: the account does not match the certificate"),
        ("First signature", "Then, a first signature",
         "A named first signer approves this exact version of the payment. If anything changes, the signature "
         "stops counting.", "firma-pendiente", "A ticket waiting for its second signature"),
        ("Signed", "Last, another person signs",
         "The second signature is never the first signer's. The approved transfers export to a pain.001 file checked against the ISO 20022 schema.", "autorizado", "A ticket authorised with two signatures"),
    ],
    # Section 3: close-ups on a board
    "board_title": "Inside your Odoo",
    "board": [
        ("tarjeta", "Six results", "Match, no match, no certificate, unreadable, manual review and not an invoice."),
        ("firmas", "Two signatures", "Never the same person twice."),
        ("tablero", "Ticket board", "New, 1st and 2nd signature, finished."),
        ("visor", "The certificate", "The bank's PDF, with its holder and IBAN."),
        ("certificados", "Certificates", "For suppliers, customers and employees. An Excel with several holders gives each one a certificate."),
        ("actividad", "Activity", "Every uploaded document, with who and when."),
    ],
    # Section 4: input half, output half
    "io_head": ["An email", "meets the certificate"],
    "io_label": "The email the supplier sent",
    "io_email": "From: accounts@talleres-brisa.example\nSubject: New bank details\n\nHello,\nfrom this month please pay "
                "invoice T-0981 into our new account:\n{doc}\n\nThank you,\nTalleres Brisa SL",
    "io_card": {"doc": "Account in the document", "cert": "Account in the certificate", "holder": "Talleres Brisa SL",
                "file": "certificate_brisa.pdf · Talleres Brisa SL"},
    "io_js": {
        "match": ["The account of the document is the one in the certificate.", "IBAN matches",
                  "The IBAN and the holder are in the certificate."],
        "mismatch": ["The account of the document is NOT the one in the certificate. Do not pay it.",
                     "IBAN does not match", "The IBAN is not in any certificate of the supplier."],
        "invalid": ["The account of the document is NOT the one in the certificate. Do not pay it.",
                    "IBAN does not match", "The IBAN is not valid (check digits)."],
        "none": ["The account could not be read in the document.", "Data not readable",
                 "No IBAN was found in the document."],
    },
    # Section 5: the ticket
    "price_title": "ORIVEXY Verify for Odoo",
    "price_lines": ["Odoo 16, 17, 18, 19 or 20", "Self-hosted or Odoo.sh", "One folder to copy, nothing else to buy", "No subscription and no expiry"],
    "price_notes": [
        ("Installation", "A step-by-step guide with video, in Spanish, with subtitles in English and Catalan.", "GUIDE", "Open the guide"),
        ("Support", "By email. The person who answers is the one who wrote the module.", "DEMO", "Write to me"),
        ("Refunds", "Odoo Apps handles the sale and the refunds, under its own policy.", "REFUND", "Read the policy"),
    ],
    "video_alt": "ORIVEXY Verify in a few seconds: a changed account, the check against the certificate and the two signatures. Fictitious data.",
    # The bank's own check next to the module
    "vs_title": "Your bank and ORIVEXY Verify", "vs_p": "They do different jobs, and they work together.", "vs_head": ["", "Your bank", "ORIVEXY Verify"],
    "vs": [
        ("What it compares", "The payee's name with the IBAN's holder", "The IBAN and the holder with the bank certificate you keep"),
        ("When", "When you send the transfer", "Before anyone signs"),
        ("Batches", "A company can opt out of the check", "The account of every payment is checked"),
        ("Two different signers", "Depends on your bank", "Always"),
        ("Who decided what", "Not kept in your Odoo", "Kept in your Odoo, and it cannot be edited there"),
        ("Asks the supplier's bank", "Yes", "No: it uses the certificates you upload"),
    ],
    "who_title": "Who is behind it", "who": "I'm Eric Muñiz, from Barcelona. I designed and wrote ORIVEXY Verify. If you write to me, I'm the one who answers.",
    "who_alt": "Eric Muñiz, developer of ORIVEXY Verify",
    "price_num": "€449.99", "price_per": "once per Odoo version",
    # Section 6: questions
    "faq_title": "Questions",
    "faq": [
        ("Does it replace my bank's Verification of Payee?", "No, it adds to it. The bank checks the name when you send the transfer; ORIVEXY checks the account against the supplier's certificate before anyone signs."),
        ("What must the requester attach?", "One document with the account: the bank file (XML or TXT), a screenshot of the transfer or the invoice. Without it, the ticket cannot ask for signatures."),
        ("Which certificates does it use?", "The ones you upload for each supplier, customer or employee, in PDF or Excel. A new one never replaces an old one."),
        ("And if there is no certificate, or it cannot read the account?", "It is never marked correct. The ticket says why, and a person decides."),
        ("Does it read screenshots and scans?", "Yes. Scans need OCR (Tesseract) on the server. A picture always goes to manual review, even when the account matches."),
        ("Does it contact the bank or send money?", "No. It exports the approved transfers to a SEPA file (pain.001) that you send to the bank. It does not prove that a certificate is authentic or that an account is active."),
        ("Which Odoo versions?", "Odoo 16, 17, 18, 19 and 20, self-hosted or on Odoo.sh. Not Odoo Online, which does not accept custom modules."),
        ("Can payment requests arrive by email?", "Yes. You connect the company mailbox (Gmail, Outlook or another) and each email becomes a ticket with its attachments."),
        ("Does any data leave my Odoo?", "Nothing is sent to ORIVEXY. Tickets, invoices, certificates and signatures stay in your Odoo, and access follows your Odoo roles."),
    ],
    # Section 7: first step, already open
    "cta_title": ["Start with", "one certificate"],
    "cta_p": "Buy the module on Odoo Apps, copy its folder into your Odoo.sh branch or addons path and upload your suppliers' "
             "certificates. The next payment is already checked.",
    "dlg": {"title": "Upload a bank certificate", "company": "Company", "company_v": "Empresa Demo SL",
            "contact": "Customer or supplier", "contact_v": "Talleres Brisa SL", "kinds": ["Customer", "Supplier"],
            "file": "Bank certificate (PDF or Excel)", "file_v": "certificate_brisa.pdf", "go": "Get it on Odoo Apps",
            "close": "Close"},
    # Footer
    "foot_notes": ["ORIVEXY Verify · Eric Muñiz Genebriera, independent developer, Spain.",
                   "Every person, company and IBAN on this page is fictitious."],
    "foot_top": "Back to top",
    "foot_links": [
        ("GUIDE", "Installation guide"),
        ("LINKEDIN", "LinkedIn"),
        ("GITHUB", "GitHub"),
        ("APPS", "Odoo Apps"),
        ("privacy.html", "Privacy"),
        ("terms.html", "Terms"),
    ],
    "foot_year": "Spain · 2026",
    "mail_label": "Write to ORIVEXY",
}

ES = {
    "action_short": "Comprar",
    "lang": "es", "path": "es/", "base": "../", "og_locale": "es_ES", "img": "es",
    "title": "ORIVEXY Verify · Comprueba cada pago a proveedores en Odoo antes de pagar",
    "desc": "Módulo de Odoo para pagos a proveedores: cada pago es un ticket, su IBAN se compara con el certificado "
            "de titularidad del banco, firman dos personas y solo entonces se genera el fichero SEPA. Odoo 16–20, "
            "servidor propio u Odoo.sh. 449,99 €, una vez por versión de Odoo.",
    "action": "Comprar en Odoo Apps",
    "hero": ["PAGA A QUIEN", "TOCA"],
    "hero_key": "Comprueba el IBAN de cada proveedor en Odoo antes de pagar.",
    "hero_sub": "ORIVEXY Verify compara cada pago con el certificado que emite el banco del proveedor y exige dos firmas antes de que exista el fichero SEPA. 449,99 €, una vez por versión de Odoo.",
    "demo": "Pedir una demo", "demo_subject": "Demo de ORIVEXY Verify",
    "hero_alt": "El validador dentro de un ticket de Odoo: la cuenta de la factura no es la del certificado del "
                "banco. Datos ficticios.",
    "ctl_label": "Documento adjunto al ticket",
    "ctl": [
        ("email", "Correo de «cuenta nueva»", "No coincide.", "IBAN no coincidente",
         "El correo pide pagar a ES04 7031 0203 4350 0060 0073; el certificado de Talleres Brisa dice "
         "ES37 7031 0202 0910 0020 0042. El ticket se pone en rojo y nadie lo puede firmar."),
        ("invoice", "Factura", "Coincide.", "IBAN coincidente",
         "La cuenta de la factura es la del certificado bancario de Suministros Nimbo, a nombre del mismo titular. "
         "El ticket puede pasar a firmas."),
        ("shot", "Captura", "Lo mira una persona.", "Revisión manual",
         "La cuenta de la captura coincide, pero una imagen nunca es prueba por sí sola: alguien la revisa antes "
         "de la primera firma."),
        ("new", "Proveedor nuevo", "Aún sin certificado.", "Sin certificado",
         "Distribuciones Ocaso no tiene certificado bancario en Odoo. Nada se da por correcto hasta que se sube."),
    ],
    "how_label": "Los cuatro pasos de un pago",
    "how": [
        ("Ticket", "Primero, un ticket por pago",
         "Un ticket de Pagos o Personal, a mano o desde un correo. Quien lo pide adjunta el fichero del banco, una "
         "captura o la factura; su Importe total es la suma de los documentos. Sin documento no hay firmas.", "tablero", "El tablero de tickets en Odoo, con pagos ficticios"),
        ("Validador", "Después, documento contra certificado",
         "Su IBAN se compara con el certificado de la misma empresa y proveedor, carácter a carácter. Una cuenta "
         "distinta sale en rojo.", "validador",
         "La pestaña Validador de un ticket: la cuenta no coincide con el certificado"),
        ("Primera firma", "Luego, una primera firma",
         "Un primer firmante con nombre aprueba esta versión exacta del pago. Si algo cambia, la firma deja de "
         "valer.", "firma-pendiente", "Un ticket pendiente de la segunda firma"),
        ("Firmado", "Por último, firma otra persona",
         "La segunda firma nunca es de quien firmó primero. Las transferencias aprobadas se exportan a un fichero pain.001 validado contra el "
         "esquema ISO 20022.", "autorizado", "Un ticket autorizado con dos firmas"),
    ],
    "board_title": "Dentro de tu Odoo",
    "board": [
        ("tarjeta", "Seis resultados", "Coincide, no coincide, sin certificado, no legible, revisión manual y no es factura."),
        ("firmas", "Dos firmas", "Nunca la misma persona dos veces."),
        ("tablero", "Tablero de tickets", "Nuevo, 1.ª y 2.ª firma, finalizado."),
        ("visor", "El certificado", "El PDF del banco, con su titular e IBAN."),
        ("certificados", "Certificados", "De proveedores, clientes y trabajadores. Un Excel con varios titulares da un certificado a cada uno."),
        ("actividad", "Actividad", "Cada documento subido, con quién y cuándo."),
    ],
    "io_head": ["Un correo", "contra el certificado"],
    "io_label": "El correo que envió el proveedor",
    "io_email": "De: cuentas@talleres-brisa.example\nAsunto: Nuevos datos bancarios\n\nHola:\na partir de este mes, "
                "pagad la factura T-0981 en nuestra cuenta nueva:\n{doc}\n\nGracias,\nTalleres Brisa SL",
    "io_card": {"doc": "Cuenta del documento", "cert": "Cuenta del certificado", "holder": "Talleres Brisa SL",
                "file": "certificado_brisa.pdf · Talleres Brisa SL"},
    "io_js": {
        "match": ["La cuenta del documento es la del certificado.", "IBAN coincidente",
                  "El IBAN y el titular están en el certificado."],
        "mismatch": ["La cuenta del documento NO es la del certificado. No la pagues.", "IBAN no coincidente",
                     "El IBAN no está en ningún certificado del proveedor."],
        "invalid": ["La cuenta del documento NO es la del certificado. No la pagues.", "IBAN no coincidente",
                    "El IBAN no es válido (dígitos de control)."],
        "none": ["No se ha podido leer la cuenta en el documento.", "Datos no legibles",
                 "No se ha encontrado ningún IBAN en el documento."],
    },
    "price_title": "ORIVEXY Verify para Odoo",
    "price_lines": ["Odoo 16, 17, 18, 19 o 20", "Servidor propio u Odoo.sh", "Una carpeta que copiar, nada más que comprar", "Sin suscripción y sin caducidad"],
    "price_notes": [
        ("Instalación", "Guía paso a paso, con vídeo.", "GUIDE", "Abrir la guía"),
        ("Soporte", "Por correo. Quien te contesta es quien ha programado el módulo.", "DEMO", "Escríbeme"),
        ("Devoluciones", "La venta y los reembolsos los gestiona Odoo Apps, con su política.", "REFUND", "Ver la política"),
    ],
    "video_alt": "ORIVEXY Verify en unos segundos: una cuenta cambiada, la comprobación contra el certificado y las dos firmas. Datos ficticios.",
    # The bank's own check next to the module
    "vs_title": "Tu banco y ORIVEXY Verify", "vs_p": "Hacen cosas distintas y se complementan.", "vs_head": ["", "Tu banco", "ORIVEXY Verify"],
    "vs": [
        ("Qué compara", "El nombre del beneficiario con el titular del IBAN", "El IBAN y el titular con el certificado bancario que guardas"),
        ("Cuándo", "Al enviar la transferencia", "Antes de que nadie firme"),
        ("Envíos por lotes", "La empresa puede renunciar a la comprobación", "Se comprueba la cuenta de cada pago"),
        ("Dos firmantes distintos", "Depende de tu banco", "Siempre"),
        ("Quién decidió qué", "No queda en tu Odoo", "Queda en tu Odoo y no se puede editar desde ahí"),
        ("Pregunta al banco del proveedor", "Sí", "No: usa los certificados que subes"),
    ],
    "who_title": "Quién está detrás", "who": "Soy Eric Muñiz, de Barcelona. He diseñado y programado ORIVEXY Verify. Si me escribes, te contesto yo.",
    "who_alt": "Eric Muñiz, desarrollador de ORIVEXY Verify",
    "price_num": "449,99 €", "price_per": "una vez por versión de Odoo",
    "faq_title": "Preguntas",
    "faq": [
        ("¿Sustituye a la verificación del beneficiario de mi banco?", "No, la complementa. El banco comprueba el nombre al enviar la transferencia; ORIVEXY comprueba la cuenta contra el certificado del proveedor antes de que nadie firme."),
        ("¿Qué tiene que adjuntar quien pide el pago?", "Un documento con la cuenta: el fichero del banco (XML o TXT), una captura de la transferencia o la factura. Sin él, el ticket no puede pedir firmas."),
        ("¿Qué certificados usa?", "Los que subes de cada proveedor, cliente o trabajador, en PDF o Excel. Uno nuevo nunca sustituye a uno anterior."),
        ("¿Y si no hay certificado o no puede leer la cuenta?", "Nunca se marca como correcto. El ticket dice por qué y decide una persona."),
        ("¿Lee capturas de pantalla y escaneados?", "Sí. Los escaneados necesitan OCR (Tesseract) en el servidor. Una imagen pasa siempre a revisión manual, aunque la cuenta coincida."),
        ("¿Consulta al banco o mueve dinero?", "No. Exporta las transferencias aprobadas a un fichero SEPA (pain.001) que tú envías al banco. No demuestra que un certificado sea auténtico ni que una cuenta esté activa."),
        ("¿Con qué versiones de Odoo funciona?", "Odoo 16, 17, 18, 19 y 20, en servidor propio o en Odoo.sh. No en Odoo Online, que no admite módulos propios."),
        ("¿Pueden llegar las solicitudes por correo?", "Sí. Conectas el buzón de la empresa (Gmail, Outlook u otro) y cada correo se convierte en un ticket con sus adjuntos."),
        ("¿Sale algún dato de mi Odoo?", "A ORIVEXY no se envía nada. Tickets, facturas, certificados y firmas se quedan en tu Odoo, y el acceso sigue los roles de tu Odoo."),
    ],
    "cta_title": ["Empieza por", "un certificado"],
    "cta_p": "Compra el módulo en Odoo Apps, copia su carpeta en tu rama de Odoo.sh o en tu ruta de addons y sube los certificados de tus "
             "proveedores. El siguiente pago ya sale comprobado.",
    "dlg": {"title": "Subir un certificado bancario", "company": "Empresa", "company_v": "Empresa Demo SL",
            "contact": "Cliente o proveedor", "contact_v": "Talleres Brisa SL", "kinds": ["Cliente", "Proveedor"],
            "file": "Certificado bancario (PDF o Excel)", "file_v": "certificado_brisa.pdf", "go": "Consíguelo en Odoo Apps",
            "close": "Cerrar"},
    "foot_notes": ["ORIVEXY Verify · Eric Muñiz Genebriera, desarrollador independiente, España.",
                   "Todas las personas, empresas e IBAN de esta página son ficticios."],
    "foot_top": "Volver arriba",
    "foot_links": [
        ("GUIDE", "Guía de instalación"),
        ("LINKEDIN", "LinkedIn"),
        ("GITHUB", "GitHub"),
        ("APPS", "Odoo Apps"),
        ("privacy.html#es", "Privacidad"),
        ("terms.html#es", "Condiciones"),
    ],
    "foot_year": "España · 2026",
    "mail_label": "Escribir a ORIVEXY",
}

CA = {
    "action_short": "Comprar",
    "lang": "ca", "path": "ca/", "base": "../", "og_locale": "ca_ES", "img": "es",
    "title": "ORIVEXY Verify · Comprova cada pagament a proveïdors a Odoo abans de pagar",
    "desc": "Mòdul d'Odoo per a pagaments a proveïdors: cada pagament és un tiquet, el seu IBAN es compara amb el "
            "certificat de titularitat del banc, signen dues persones i només llavors es genera el fitxer SEPA. "
            "Odoo 16–20, servidor propi o Odoo.sh. 449,99 €, una vegada per versió d'Odoo.",
    "action": "Comprar a Odoo Apps",
    "hero": ["PAGA A QUI", "TOCA"],
    "hero_key": "Comprova l'IBAN de cada proveïdor a Odoo abans de pagar.",
    "hero_sub": "ORIVEXY Verify compara cada pagament amb el certificat que emet el banc del proveïdor i exigeix dues signatures abans que existeixi el fitxer SEPA. 449,99 €, una vegada per versió d'Odoo.",
    "demo": "Demanar una demo", "demo_subject": "Demo d'ORIVEXY Verify",
    "hero_alt": "El validador dins d'un tiquet d'Odoo: el compte de la factura no és el del certificat del banc. "
                "Dades fictícies.",
    "ctl_label": "Document adjunt al tiquet",
    "ctl": [
        ("email", "Correu de «compte nou»", "No coincideix.", "IBAN no coincident",
         "El correu demana pagar a ES04 7031 0203 4350 0060 0073; el certificat de Talleres Brisa diu "
         "ES37 7031 0202 0910 0020 0042. El tiquet es posa en vermell i ningú no el pot signar."),
        ("invoice", "Factura", "Coincideix.", "IBAN coincident",
         "El compte de la factura és el del certificat bancari de Suministros Nimbo, a nom del mateix titular. El "
         "tiquet pot passar a signatures."),
        ("shot", "Captura", "El mira una persona.", "Revisió manual",
         "El compte de la captura coincideix, però una imatge mai no és prova per si sola: algú la revisa abans de "
         "la primera signatura."),
        ("new", "Proveïdor nou", "Encara sense certificat.", "Sense certificat",
         "Distribuciones Ocaso no té certificat bancari a Odoo. Res no es dona per correcte fins que se'n puja un."),
    ],
    "how_label": "Els quatre passos d'un pagament",
    "how": [
        ("Tiquet", "Primer, un tiquet per pagament",
         "Un tiquet de Pagaments o Personal, a mà o des d'un correu. Qui el demana adjunta el fitxer del banc, una "
         "captura o la factura; el seu Import total és la suma dels documents. Sense document no hi ha signatures.", "tablero", "El tauler de tiquets a Odoo, amb pagaments ficticis"),
        ("Validador", "Després, document contra certificat",
         "El seu IBAN es compara amb el certificat de la mateixa empresa i proveïdor, caràcter a caràcter. Un "
         "compte diferent surt en vermell.", "validador",
         "La pestanya Validador d'un tiquet: el compte no coincideix amb el certificat"),
        ("Primera signatura", "Llavors, una primera signatura",
         "Un primer signant amb nom aprova aquesta versió exacta del pagament. Si alguna cosa canvia, la signatura "
         "deixa de valer.", "firma-pendiente", "Un tiquet pendent de la segona signatura"),
        ("Signat", "Finalment, signa una altra persona",
         "La segona signatura mai no és de qui ha signat primer. Les transferències aprovades s'exporten a un fitxer pain.001 validat contra "
         "l'esquema ISO 20022.", "autorizado", "Un tiquet autoritzat amb dues signatures"),
    ],
    "board_title": "Dins del teu Odoo",
    "board": [
        ("tarjeta", "Sis resultats", "Coincideix, no coincideix, sense certificat, no llegible, revisió manual i no és factura."),
        ("firmas", "Dues signatures", "Mai la mateixa persona dues vegades."),
        ("tablero", "Tauler de tiquets", "Nou, 1a i 2a signatura, finalitzat."),
        ("visor", "El certificat", "El PDF del banc, amb el titular i l'IBAN."),
        ("certificados", "Certificats", "De proveïdors, clients i treballadors. Un Excel amb diversos titulars dona un certificat a cadascun."),
        ("actividad", "Activitat", "Cada document pujat, amb qui i quan."),
    ],
    "io_head": ["Un correu", "contra el certificat"],
    "io_label": "El correu que va enviar el proveïdor",
    "io_email": "De: comptes@talleres-brisa.example\nAssumpte: Noves dades bancàries\n\nHola,\na partir d'aquest mes, "
                "pagueu la factura T-0981 al nostre compte nou:\n{doc}\n\nGràcies,\nTalleres Brisa SL",
    "io_card": {"doc": "Compte del document", "cert": "Compte del certificat", "holder": "Talleres Brisa SL",
                "file": "certificado_brisa.pdf · Talleres Brisa SL"},
    "io_js": {
        "match": ["El compte del document és el del certificat.", "IBAN coincident",
                  "L'IBAN i el titular són al certificat."],
        "mismatch": ["El compte del document NO és el del certificat. No el paguis.", "IBAN no coincident",
                     "L'IBAN no és a cap certificat del proveïdor."],
        "invalid": ["El compte del document NO és el del certificat. No el paguis.", "IBAN no coincident",
                    "L'IBAN no és vàlid (dígits de control)."],
        "none": ["No s'ha pogut llegir el compte al document.", "Dades no llegibles",
                 "No s'ha trobat cap IBAN al document."],
    },
    "price_title": "ORIVEXY Verify per a Odoo",
    "price_lines": ["Odoo 16, 17, 18, 19 o 20", "Servidor propi o Odoo.sh", "Una carpeta per copiar, res més per comprar", "Sense subscripció i sense caducitat"],
    "price_notes": [
        ("Instal·lació", "Guia pas a pas, amb vídeo, en castellà i amb subtítols en català.", "GUIDE", "Obrir la guia"),
        ("Suport", "Per correu. Qui et respon és qui ha programat el mòdul.", "DEMO", "Escriu-me"),
        ("Devolucions", "La venda i els reemborsaments els gestiona Odoo Apps, amb la seva política.", "REFUND", "Veure la política"),
    ],
    "video_alt": "ORIVEXY Verify en uns segons: un compte canviat, la comprovació contra el certificat i les dues signatures. Dades fictícies.",
    # The bank's own check next to the module
    "vs_title": "El teu banc i ORIVEXY Verify", "vs_p": "Fan coses diferents i es complementen.", "vs_head": ["", "El teu banc", "ORIVEXY Verify"],
    "vs": [
        ("Què compara", "El nom del beneficiari amb el titular de l'IBAN", "L'IBAN i el titular amb el certificat bancari que guardes"),
        ("Quan", "En enviar la transferència", "Abans que ningú signi"),
        ("Enviaments per lots", "L'empresa pot renunciar a la comprovació", "Es comprova el compte de cada pagament"),
        ("Dos signants diferents", "Depèn del teu banc", "Sempre"),
        ("Qui va decidir què", "No queda al teu Odoo", "Queda al teu Odoo i no es pot editar des d'allà"),
        ("Pregunta al banc del proveïdor", "Sí", "No: fa servir els certificats que puges"),
    ],
    "who_title": "Qui hi ha darrere", "who": "Soc l'Eric Muñiz, de Barcelona. He dissenyat i programat ORIVEXY Verify. Si m'escrius, et responc jo.",
    "who_alt": "Eric Muñiz, desenvolupador d'ORIVEXY Verify",
    "price_num": "449,99 €", "price_per": "una vegada per versió d'Odoo",
    "faq_title": "Preguntes",
    "faq": [
        ("Substitueix la verificació del beneficiari del meu banc?", "No, la complementa. El banc comprova el nom en enviar la transferència; ORIVEXY comprova el compte contra el certificat del proveïdor abans que ningú signi."),
        ("Què ha d'adjuntar qui demana el pagament?", "Un document amb el compte: el fitxer del banc (XML o TXT), una captura de la transferència o la factura. Sense això, el tiquet no pot demanar signatures."),
        ("Quins certificats fa servir?", "Els que puges de cada proveïdor, client o treballador, en PDF o Excel. Un de nou mai no en substitueix un d'anterior."),
        ("I si no hi ha certificat o no pot llegir el compte?", "Mai no es marca com a correcte. El tiquet diu per què i decideix una persona."),
        ("Llegeix captures de pantalla i escanejats?", "Sí. Els escanejats necessiten OCR (Tesseract) al servidor. Una imatge passa sempre a revisió manual, encara que el compte coincideixi."),
        ("Consulta el banc o mou diners?", "No. Exporta les transferències aprovades a un fitxer SEPA (pain.001) que tu envies al banc. No demostra que un certificat sigui autèntic ni que un compte estigui actiu."),
        ("Amb quines versions d'Odoo funciona?", "Odoo 16, 17, 18, 19 i 20, en servidor propi o a Odoo.sh. No a Odoo Online, que no admet mòduls propis."),
        ("Poden arribar les sol·licituds per correu?", "Sí. Connectes la bústia de l'empresa (Gmail, Outlook o una altra) i cada correu es converteix en un tiquet amb els seus adjunts."),
        ("Surt cap dada del meu Odoo?", "A ORIVEXY no s'hi envia res. Tiquets, factures, certificats i signatures es queden al teu Odoo, i l'accés segueix els rols del teu Odoo."),
    ],
    "cta_title": ["Comença per", "un certificat"],
    "cta_p": "Compra el mòdul a Odoo Apps, copia la seva carpeta a la teva branca d'Odoo.sh o a la ruta d'addons i puja els certificats "
             "dels teus proveïdors. El pagament següent ja surt comprovat.",
    "dlg": {"title": "Pujar un certificat bancari", "company": "Empresa", "company_v": "Empresa Demo SL",
            "contact": "Client o proveïdor", "contact_v": "Talleres Brisa SL", "kinds": ["Client", "Proveïdor"],
            "file": "Certificat bancari (PDF o Excel)", "file_v": "certificado_brisa.pdf", "go": "Aconsegueix-lo a Odoo Apps",
            "close": "Tancar"},
    "foot_notes": ["ORIVEXY Verify · Eric Muñiz Genebriera, desenvolupador independent, Espanya.",
                   "Totes les persones, empreses i IBAN d'aquesta pàgina són ficticis."],
    "foot_top": "Tornar a dalt",
    "foot_links": [
        ("GUIDE", "Guia d'instal·lació"),
        ("LINKEDIN", "LinkedIn"),
        ("GITHUB", "GitHub"),
        ("APPS", "Odoo Apps"),
        ("privacy.html#es", "Privadesa"),
        ("terms.html#es", "Condicions"),
    ],
    "foot_year": "Espanya · 2026",
    "mail_label": "Escriure a ORIVEXY",
}

LANGS = [EN, ES, CA]
