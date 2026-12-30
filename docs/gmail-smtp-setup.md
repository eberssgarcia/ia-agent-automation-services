# Informes por Gmail con STARTTLS

[Volver al README](../README.md)

**Objetivo.** Configurar el remitente y comprobar la entrega del informe sin guardar credenciales en Git. Se necesita una cuenta remitente autorizada, permiso para administrar Secrets y un destinatario confirmado. La cuenta del remitente puede ser diferente de la del destinatario.

## 1. Activar la verificación en dos pasos

1. Abre tu [Cuenta de Google](https://myaccount.google.com/) y confirma que has elegido la cuenta que enviará los mensajes.
2. En [Seguridad](https://myaccount.google.com/security) busca la sección sobre cómo inicias sesión en Google.
3. Abre **Verificación en dos pasos**. Si ya está activa, continúa con el siguiente apartado.
4. Si está disponible, actívala siguiendo las indicaciones de identidad y segundo factor de Google. Vuelve a comprobar su estado. Consulta la [guía de verificación](https://support.google.com/accounts/answer/185839) si la interfaz difiere.

## 2. Generar una credencial específica

1. Abre [Contraseñas de aplicación](https://myaccount.google.com/apppasswords) y vuelve a autenticarte si Google lo solicita. Esta página requiere una sesión y su disponibilidad depende de las políticas de cuenta. Si el enlace no abre, consulta la [ayuda de Google](https://support.google.com/accounts/answer/185833).
2. Si la opción está disponible, asigna un nombre reconocible como `GitHub Actions - Quality Engineer Agent` y genera la credencial.
3. Copia el código de 16 caracteres sin espacios de agrupación. Pégalo directamente en el Secret `SMTP_PASSWORD`. No uses la contraseña principal. Evita capturas, terminales, incidencias y archivos de texto.
4. Confirma que el nombre del Secret aparece en GitHub. Si pierdes el código, genera otro y revoca el anterior.

**Si no aparece la opción**, comprueba la verificación en dos pasos. Las cuentas de trabajo o estudios, la Protección Avanzada y la verificación configurada exclusivamente con llaves de seguridad pueden restringirla. Consulta al administrador o usa un servicio SMTP aprobado que admita STARTTLS y autenticación con usuario y credencial. OAuth requiere adaptar el cliente. Mantén las protecciones de la cuenta. Consulta las [condiciones de Google](https://support.google.com/accounts/answer/185833).

## 3. Guardar los valores en GitHub

En [Repository secrets](https://github.com/eberssgarcia/ia-agent-automation-services/settings/secrets/actions) selecciona **New repository secret**, completa **Name** y **Secret** y pulsa **Add secret** por cada fila. Revisa antes los [permisos del workflow](github-actions-setup.md).

| Name exacto | Contenido |
|---|---|
| `SMTP_HOST` | `smtp.gmail.com` |
| `SMTP_PORT` | `587`. También es el valor predeterminado si falta. |
| `SMTP_USER` | Dirección completa de la cuenta remitente |
| `SMTP_PASSWORD` | Contraseña de aplicación recién generada |
| `SMTP_FROM` | Dirección del remitente autorizado, normalmente la misma de `SMTP_USER` |
| `SMTP_TO` | Dirección de destino acordada para el informe diario. Mantenerla en Secrets. |

[send_email.py](../automation/ci/send_email.py) abre una conexión SMTP y ejecuta `starttls` con validación de certificado antes de autenticarse. Gmail también ofrece TLS implícito en 465, que requiere otro modo de conexión. Cambiar solamente el puerto a 465 provocaría un error. Véanse los [puertos oficiales de Gmail](https://developers.google.com/workspace/gmail/imap/imap-smtp).

## 4. Validar el informe y la entrega

1. Para comprobar la construcción del mensaje sin contactar a Gmail ejecuta desde la raíz `python3 -m unittest discover -s automation/ci -v`. El cliente SMTP está simulado.
2. Solo para un envío real autorizado, configura la **Variable** de repositorio `EMAIL_ENABLED` con `true`. En **Actions → Daily API tests → Run workflow** elige `feature/develop`, QA y `smoke`. Confirma el envío previsto antes de iniciar el run.
3. Abre **tests → Build sanitized reports** y **Notify by email**. Si el envío termina en verde, el servidor aceptó el mensaje. Confirma la entrega en la bandeja del destinatario buscando `Daily API Quality Report` y compara el ID del informe. Un ejemplo de asunto es `[PASSED][QA][SMOKE] Daily API Quality Report`.
4. Si el mensaje falta, revisa Spam, filtros, remitente autorizado y `SMTP_TO`. Ante un error SMTP revisa nombres y ámbito de Secrets, cuenta, vigencia de la credencial, conectividad y puerto. No imprimas el entorno ni actives trazas de autenticación.
5. Para omitir futuros envíos **manuales** retira la variable o usa `false`. Las ejecuciones programadas intentan enviar el mensaje si se construye el informe, incluso si Maven falla.

## 5. Rotar o revocar

Para una rotación planificada, genera una nueva contraseña de aplicación, edita `SMTP_PASSWORD` desde el lápiz del Secret y guarda el reemplazo. Valida en el siguiente envío autorizado y elimina la credencial anterior en la página de contraseñas de aplicación. Google revoca estas credenciales al cambiar la contraseña de la cuenta. Ante una exposición, revoca primero la credencial afectada y revisa accesos e historial. Borrar un Secret de GitHub no revoca la credencial en Google.
