"""Texts of the landing page in English, Spanish and Catalan (2026-11-18, module 0.1). All data is fictitious: every
IBAN has valid IBAN check digits but an impossible Spanish bank code (7031) and wrong account check digits, so it
cannot belong to a real account. They are the same accounts the screenshots in img/v2 show."""

MAIL = "ericmunizgeneb@gmail.com"
APPS = "https://apps.odoo.com/apps/modules/{v}/orivexy_payments"

IB = {
    "doc": "ES04 7031 0203 4350 0060 0073",    # Talleres Brisa's "new account" in the email / invoice
    "cert": "ES37 7031 0202 0910 0020 0042",   # the account in Talleres Brisa's bank certificate
}

EN = {
    "foot_credit": "Pictures: <a href=\"https://commons.wikimedia.org/wiki/File:ChequeRockeEyton.jpg\">cheque, Ludlow Old Bank</a> (public domain) and <a href=\"https://commons.wikimedia.org/wiki/File:Chequebook_(AM_793743-1).jpg\">chequebook, Bank of New Zealand</a> (CC BY 4.0), via Wikimedia Commons",
    "cheque_alt": "An unused cheque of the Ludlow Old Bank, England, 19th century, with its blank payee line", "cheque_cap": "Ludlow Old Bank cheque, 19th century.",
    "book_alt": "A 19th-century chequebook of the Bank of New Zealand, open on its stubs", "book_cap": "Bank of New Zealand chequebook, 19th century.",
    "action_short": "Buy now",
    "lang": "en", "path": "", "base": "", "og_locale": "en_GB", "img": "en",
    "title": "ORIVEXY Verify · Check every supplier payment in Odoo before you pay",
    "desc": "Odoo module for supplier payments: each payment is a ticket, its IBAN is checked against the bank's "
            "ownership certificate, two people sign and only then the SEPA file is made. Odoo 15–20, self-hosted or "
            "Odoo.sh. €449.99, once per Odoo version.",
    "action": "Buy on Odoo Apps",
    "hero": ["PAY THE", "RIGHT PERSON"],
    "hero_sub": "ORIVEXY Verify is an Odoo module that checks each supplier payment against the bank's ownership "
                "certificate and needs two signatures before the SEPA file exists. €449.99, once per Odoo version.",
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
         "The second signature is never the first signer's. Personal (payroll) tickets then add the Payroll receipt "
         "step. The approved transfers export to a pain.001 file checked against the ISO 20022 schema.", "autorizado", "A ticket authorised with two signatures"),
    ],
    # Section 3: close-ups on a board
    "board_title": "Inside your Odoo",
    "board": [
        ("certificados", "Certificates", "For suppliers, customers and employees. PDF or Excel, never overwritten."),
        ("subir", "Upload", "An Excel with several holders gives each one a certificate."),
        ("semaforo", "Six results", "Match, no match, no certificate, unreadable, manual review and not an invoice."),
        ("visor", "See the file", "The bank's PDF, with its holder and IBAN."),
        ("firmas", "Two signatures", "Never the same person twice."),
        ("tablero", "Ticket board", "New, 1st and 2nd signature, payroll receipt, finished."),
        ("panel", "Main panel", "Pending, first and second signature, completed."),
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
    "price_lines": ["Version 0.1 · Odoo 15, 16, 17, 18, 19 or 20", "Self-hosted or Odoo.sh",
                    "One folder to copy, nothing else to buy", "No subscription and no expiry"],
    "price_num": "€449.99", "price_per": "once per Odoo version",
    # Section 6: questions
    "faq_title": "Questions",
    "faq": [
        ("Does it replace my bank's Verification of Payee?",
         "No, it adds to it. Since October 2025 euro-area banks check the payee's name on each transfer, but a "
         "company can opt out of that check for batches. ORIVEXY checks each payment against the certificate "
         "issued by the supplier's own bank before anything is signed, and keeps a record of who decided what."),
        ("What must the requester attach?",
         "One document with the account: the bank file (XML or TXT), a screenshot of the transfer entered in the "
         "bank, or the invoice. Without a document the ticket cannot ask for signatures."),
        ("Which certificates does it use?",
         "The bank certificates of the same company and the same supplier, customer or employee, in PDF or Excel, "
         "each with its upload date; a new one never replaces an old one. Those uploaded in Certificates are kept "
         "for every ticket; one uploaded to a ticket serves only that ticket. An Excel with several holders and "
         "IBANs gives each one a certificate, and if the uploader is not a validator it waits for approval."),
        ("And if there is no certificate, or it cannot read the account?",
         "It is never marked correct. The ticket says “No certificate” or “Data not readable” and why, and a "
         "person decides."),
        ("Does it read screenshots and scans?",
         "Yes: scanned documents need OCR (Tesseract) on the server, and a screenshot asks for its holder, IBAN and amount when it is uploaded. A picture is never taken as valid on its own: even "
         "when the account matches, it goes to manual review. Every IBAN is checked by country, length and ISO "
         "13616 check digits."),
        ("Does it contact the bank or send money?",
         "No. It compares your documents with the certificates you uploaded, exports the approved transfers to a "
         "pain.001 file (checked against the ISO 20022 schema) that you send to the bank, and keeps the record. It does not prove that a certificate is authentic or that an account is "
         "active."),
        ("Which Odoo versions?",
         "Odoo 15, 16, 17, 18, 19 and 20, self-hosted or on Odoo.sh. Not Odoo Online: it does not accept custom "
         "modules. The price, €449.99 once, is per Odoo version."),
        ("Can payment requests arrive by email?",
         "Yes, from Gmail or Outlook, and no password is stored: you forward the mailbox to the address shown in "
         "Configuration. Each email becomes a ticket with its attachments, and a subject like “Payments - Holder - "
         "Amount” fills it in. The confirmation code Gmail sends for the forwarding appears in Configuration."),
        ("Payments or Personal tickets?",
         "Every ticket is one of the two. Personal tickets, for payroll, add the Payroll receipt step after the two "
         "signatures. In both, the Total is the sum of the ticket's documents."),
        ("Does any data leave my Odoo?",
         "No. Everything stays in your Odoo: tickets, messages, signatures and results in its database, and "
         "invoices and certificates in that database's own file folders. The validator runs inside your Odoo and the module makes no "
         "external calls: nothing is sent to ORIVEXY or anyone else. Access follows your Odoo roles and every action "
         "is logged in a history that cannot be edited from Odoo; any tampering shows (SHA-256)."),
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
    "foot_links": [("APPS", "Odoo Apps"), ("privacy.html", "Privacy"), ("terms.html", "Terms")],
    "foot_year": "Spain · 2026",
    "mail_label": "Write to ORIVEXY",
}

ES = {
    "foot_credit": "Imágenes: <a href=\"https://commons.wikimedia.org/wiki/File:ChequeRockeEyton.jpg\">cheque, Ludlow Old Bank</a> (dominio público) y <a href=\"https://commons.wikimedia.org/wiki/File:Chequebook_(AM_793743-1).jpg\">talonario, Bank of New Zealand</a> (CC BY 4.0), vía Wikimedia Commons",
    "cheque_alt": "Un cheque sin usar del Ludlow Old Bank, Inglaterra, siglo XIX, con la línea del beneficiario en blanco", "cheque_cap": "Cheque del Ludlow Old Bank, siglo XIX.",
    "book_alt": "Un talonario del Bank of New Zealand, siglo XIX, abierto por las matrices", "book_cap": "Talonario del Bank of New Zealand, siglo XIX.",
    "action_short": "Comprar",
    "lang": "es", "path": "es/", "base": "../", "og_locale": "es_ES", "img": "es",
    "title": "ORIVEXY Verify · Comprueba cada pago a proveedores en Odoo antes de pagar",
    "desc": "Módulo de Odoo para pagos a proveedores: cada pago es un ticket, su IBAN se compara con el certificado "
            "de titularidad del banco, firman dos personas y solo entonces se genera el fichero SEPA. Odoo 15–20, "
            "autoalojado u Odoo.sh. 449,99 €, una vez por versión de Odoo.",
    "action": "Comprar en Odoo Apps",
    "hero": ["PAGA A QUIEN", "TOCA"],
    "hero_sub": "ORIVEXY Verify es un módulo de Odoo que compara cada pago a proveedores con el certificado de "
                "titularidad del banco y exige dos firmas antes de que exista el fichero SEPA. 449,99 €, una vez por "
                "versión de Odoo.",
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
         "La segunda firma nunca es de quien firmó primero. Los tickets Personal (nóminas) añaden después la fase "
         "Comprobante de nóminas. Las transferencias aprobadas se exportan a un fichero pain.001 validado contra el "
         "esquema ISO 20022.", "autorizado", "Un ticket autorizado con dos firmas"),
    ],
    "board_title": "Dentro de tu Odoo",
    "board": [
        ("certificados", "Certificados", "De proveedores, clientes y trabajadores. PDF o Excel, nunca se sobrescriben."),
        ("subir", "Subir", "Un Excel con varios titulares da un certificado a cada uno."),
        ("semaforo", "Seis resultados", "Coincide, no coincide, sin certificado, no legible, revisión manual y no es factura."),
        ("visor", "Ver el archivo", "El PDF del banco, con su titular e IBAN."),
        ("firmas", "Dos firmas", "Nunca la misma persona dos veces."),
        ("tablero", "Tablero de tickets", "Nuevo, 1.ª y 2.ª firma, comprobante de nóminas, finalizado."),
        ("panel", "Panel principal", "Pendientes, primera y segunda firma, finalizados."),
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
    "price_lines": ["Versión 0.1 · Odoo 15, 16, 17, 18, 19 o 20", "Autoalojado u Odoo.sh",
                    "Una carpeta que copiar, nada más que comprar", "Sin suscripción y sin caducidad"],
    "price_num": "449,99 €", "price_per": "una vez por versión de Odoo",
    "faq_title": "Preguntas",
    "faq": [
        ("¿Sustituye a la verificación del beneficiario de mi banco?",
         "No, la complementa. Desde octubre de 2025 los bancos de la zona euro comprueban el nombre del "
         "beneficiario en cada transferencia, pero la empresa puede renunciar a esa comprobación en los envíos por "
         "lotes. ORIVEXY compara cada pago con el certificado que emite el banco del proveedor antes de firmar nada, "
         "y deja constancia de quién decidió qué."),
        ("¿Qué tiene que adjuntar quien pide la firma?",
         "Un documento con la cuenta: el fichero del banco (XML o TXT), una captura de la transferencia introducida "
         "en el banco o la factura. Sin documento, el ticket no puede pedir firmas."),
        ("¿Qué certificados usa?",
         "Los certificados bancarios de la misma empresa y el mismo proveedor, cliente o trabajador, en PDF o Excel, "
         "cada uno con su fecha de subida; uno nuevo nunca sustituye a uno anterior. Los subidos en Certificados "
         "se guardan para todos los tickets; uno subido a un ticket sirve solo a ese ticket. Un Excel con varios "
         "titulares e IBAN da un certificado a cada uno y, si lo sube quien no es validador, espera aprobación."),
        ("¿Y si no hay certificado o no puede leer la cuenta?",
         "Nunca se marca como correcto. El ticket dice «Sin certificado» o «Datos no legibles» y por qué, y decide "
         "una persona."),
        ("¿Lee capturas de pantalla y escaneados?",
         "Sí: los escaneados necesitan OCR (Tesseract) en el servidor, y una captura pide su titular, IBAN e importe al subirla. Una imagen nunca se da por válida sola: "
         "aunque la cuenta coincida, pasa a revisión manual. Cada IBAN se valida por país, longitud y dígitos de "
         "control ISO 13616."),
        ("¿Consulta al banco o mueve dinero?",
         "No. Compara tus documentos con los certificados que has subido, exporta las transferencias aprobadas a un "
         "fichero pain.001 (validado contra el esquema ISO 20022) que tú envías al banco y guarda el registro. No demuestra que un certificado sea auténtico ni que una cuenta esté activa."),
        ("¿Con qué versiones de Odoo funciona?",
         "Odoo 15, 16, 17, 18, 19 y 20, autoalojado o en Odoo.sh. No en Odoo Online: no admite módulos propios. "
         "El precio, 449,99 € una vez, es por versión de Odoo."),
        ("¿Pueden llegar las solicitudes por correo?",
         "Sí, desde Gmail u Outlook, sin guardar contraseñas: reenvías el buzón a la dirección que aparece en "
         "Configuración. Cada correo se convierte en un ticket con sus adjuntos, y un asunto como «Pagos - Titular - "
         "Importe» lo rellena. El código de confirmación que envía Gmail para el reenvío aparece en Configuración."),
        ("¿Tickets de Pagos o Personal?",
         "Cada ticket es de uno de los dos tipos. Los Personal, para nóminas, añaden la fase Comprobante de nóminas "
         "tras las dos firmas. En los dos, el Importe total es la suma de los documentos del ticket."),
        ("¿Sale algún dato de mi Odoo?",
         "No. Todo queda en tu Odoo: tickets, mensajes, firmas y resultados en su base de datos, y facturas y "
         "certificados en las carpetas de archivos de esa misma base de datos. El validador funciona dentro de tu Odoo y el módulo no hace "
         "llamadas externas: no se envía nada a ORIVEXY ni a nadie. El acceso sigue los roles de tu Odoo y cada "
         "acción queda en un historial que no se puede editar desde Odoo; cualquier manipulación se detecta "
         "(SHA-256)."),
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
    "foot_links": [("APPS", "Odoo Apps"), ("privacy.html", "Privacidad"), ("terms.html", "Condiciones")],
    "foot_year": "España · 2026",
    "mail_label": "Escribir a ORIVEXY",
}

CA = {
    "foot_credit": "Imatges: <a href=\"https://commons.wikimedia.org/wiki/File:ChequeRockeEyton.jpg\">xec, Ludlow Old Bank</a> (domini públic) i <a href=\"https://commons.wikimedia.org/wiki/File:Chequebook_(AM_793743-1).jpg\">talonari, Bank of New Zealand</a> (CC BY 4.0), via Wikimedia Commons",
    "cheque_alt": "Un xec sense fer servir del Ludlow Old Bank, Anglaterra, segle XIX, amb la línia del beneficiari en blanc", "cheque_cap": "Xec del Ludlow Old Bank, segle XIX.",
    "book_alt": "Un talonari del Bank of New Zealand, segle XIX, obert per les matrius", "book_cap": "Talonari del Bank of New Zealand, segle XIX.",
    "action_short": "Comprar",
    "lang": "ca", "path": "ca/", "base": "../", "og_locale": "ca_ES", "img": "es",
    "title": "ORIVEXY Verify · Comprova cada pagament a proveïdors a Odoo abans de pagar",
    "desc": "Mòdul d'Odoo per a pagaments a proveïdors: cada pagament és un tiquet, el seu IBAN es compara amb el "
            "certificat de titularitat del banc, signen dues persones i només llavors es genera el fitxer SEPA. "
            "Odoo 15–20, autoallotjat o Odoo.sh. 449,99 €, una vegada per versió d'Odoo.",
    "action": "Comprar a Odoo Apps",
    "hero": ["PAGA A QUI", "TOCA"],
    "hero_sub": "ORIVEXY Verify és un mòdul d'Odoo que compara cada pagament a proveïdors amb el certificat de "
                "titularitat del banc i exigeix dues signatures abans que existeixi el fitxer SEPA. 449,99 €, una "
                "vegada per versió d'Odoo.",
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
         "La segona signatura mai no és de qui ha signat primer. Els tiquets Personal (nòmines) hi afegeixen la fase "
         "Comprovant de nòmines. Les transferències aprovades s'exporten a un fitxer pain.001 validat contra "
         "l'esquema ISO 20022.", "autorizado", "Un tiquet autoritzat amb dues signatures"),
    ],
    "board_title": "Dins del teu Odoo",
    "board": [
        ("certificados", "Certificats", "De proveïdors, clients i treballadors. PDF o Excel, mai no se sobreescriuen."),
        ("subir", "Pujar", "Un Excel amb diversos titulars dona un certificat a cadascun."),
        ("semaforo", "Sis resultats", "Coincideix, no coincideix, sense certificat, no llegible, revisió manual i no és factura."),
        ("visor", "Veure el fitxer", "El PDF del banc, amb el titular i l'IBAN."),
        ("firmas", "Dues signatures", "Mai la mateixa persona dues vegades."),
        ("tablero", "Tauler de tiquets", "Nou, 1a i 2a signatura, comprovant de nòmines, finalitzat."),
        ("panel", "Panell principal", "Pendents, primera i segona signatura, finalitzats."),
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
    "price_lines": ["Versió 0.1 · Odoo 15, 16, 17, 18, 19 o 20", "Autoallotjat o Odoo.sh",
                    "Una carpeta per copiar, res més per comprar", "Sense subscripció i sense caducitat"],
    "price_num": "449,99 €", "price_per": "una vegada per versió d'Odoo",
    "faq_title": "Preguntes",
    "faq": [
        ("Substitueix la verificació del beneficiari del meu banc?",
         "No, la complementa. Des d'octubre de 2025 els bancs de la zona euro comproven el nom del beneficiari en "
         "cada transferència, però l'empresa pot renunciar a aquesta comprovació en els enviaments per lots. "
         "ORIVEXY compara cada pagament amb el certificat que emet el banc del proveïdor abans de signar res, i "
         "deixa constància de qui va decidir què."),
        ("Què ha d'adjuntar qui demana la signatura?",
         "Un document amb el compte: el fitxer del banc (XML o TXT), una captura de la transferència introduïda al "
         "banc o la factura. Sense document, el tiquet no pot demanar signatures."),
        ("Quins certificats fa servir?",
         "Els certificats bancaris de la mateixa empresa i el mateix proveïdor, client o treballador, en PDF o "
         "Excel, cadascun amb la data de pujada; un de nou mai no en substitueix un d'anterior. Els pujats a "
         "Certificats es guarden per a tots els tiquets; un de pujat a un tiquet serveix només per a aquell tiquet. "
         "Un Excel amb diversos titulars i IBAN dona un certificat a cadascun i, si el puja qui no és validador, "
         "espera aprovació."),
        ("I si no hi ha certificat o no pot llegir el compte?",
         "Mai no es marca com a correcte. El tiquet diu «Sense certificat» o «Dades no llegibles» i per què, i "
         "decideix una persona."),
        ("Llegeix captures de pantalla i escanejats?",
         "Sí: els escanejats necessiten OCR (Tesseract) al servidor, i una captura demana el seu titular, IBAN i import en pujar-la. Una imatge mai no es dona per vàlida sola: encara "
         "que el compte coincideixi, passa a revisió manual. Cada IBAN es valida per país, longitud i dígits de "
         "control ISO 13616."),
        ("Consulta el banc o mou diners?",
         "No. Compara els teus documents amb els certificats que has pujat, exporta les transferències aprovades a "
         "un fitxer pain.001 (validat contra l'esquema ISO 20022) que tu envies al banc i guarda el registre. No demostra que un certificat sigui autèntic ni que un compte estigui actiu."),
        ("Amb quines versions d'Odoo funciona?",
         "Odoo 15, 16, 17, 18, 19 i 20, autoallotjat o a Odoo.sh. No a Odoo Online: no admet mòduls propis. El "
         "preu, 449,99 € una vegada, és per versió d'Odoo."),
        ("Poden arribar les sol·licituds per correu?",
         "Sí, des de Gmail o Outlook, sense desar contrasenyes: reenvies la bústia a l'adreça que surt a "
         "Configuració. Cada correu es converteix en un tiquet amb els seus adjunts, i un assumpte com «Pagos - "
         "Titular - Importe» l'emplena. El codi de confirmació que envia Gmail per al reenviament surt a "
         "Configuració."),
        ("Tiquets de Pagaments o Personal?",
         "Cada tiquet és d'un dels dos tipus. Els Personal, per a nòmines, afegeixen la fase Comprovant de "
         "nòmines després de les dues signatures. En tots dos, l'Import total és la suma dels documents del tiquet."),
        ("Surt cap dada del meu Odoo?",
         "No. Tot queda al teu Odoo: tiquets, missatges, signatures i resultats a la seva base de dades, i "
         "factures i certificats a les carpetes d'arxius d'aquesta mateixa base de dades. El validador funciona dins del teu Odoo i el mòdul no fa "
         "crides externes: no s'envia res a ORIVEXY ni a ningú. L'accés segueix els rols del teu Odoo i cada acció "
         "queda en un historial que no es pot editar des d'Odoo; qualsevol manipulació es detecta (SHA-256)."),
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
    "foot_links": [("APPS", "Odoo Apps"), ("privacy.html", "Privadesa"), ("terms.html", "Condicions")],
    "foot_year": "Espanya · 2026",
    "mail_label": "Escriure a ORIVEXY",
}

LANGS = [EN, ES, CA]
