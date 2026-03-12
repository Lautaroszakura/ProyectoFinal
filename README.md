# ProyectoFinal

Alumno: Szakura Lautaro Ivan
comision: 84730

Una aplicación web de prueba desarrollada con **Django** para gestionar páginas y mensajes de usuarios.  
Incluye autenticación de usuarios, CRUD de páginas, envío y recepción de mensajes.

Distribuidora/
└─ src/
   ├─ manage.py
   ├─ distribuidora/
   │   └─ settings.py, urls.py, wsgi.py, asgi.py
   ├─ pages/
   │   ├─ models.py, views.py, forms.py, urls.py
   │   └─ templates/pages/
   │       ├─ pages_list.html
   │       ├─ page_detail.html
   │       ├─ page_form.html
   │       └─ page_confirm_delete.html
   └─ templates/
       ├─ base.html
       ├─ home.html
       ├─ about.html
       └─ registration/
           ├─ login.html
           └─ signup.html
       └─ messages/
           ├─ messages_list.html
           └─ message_form.html

URLs principales

Home: /

About: /about/

Pages: /pages/

Crear Página: /pages/create/

Mensajes: /messages/

Enviar Mensaje: /messages/send/

Signup: /signup/

Login: /login/

Logout: /logout/

Las páginas y mensajes requieren usuario logueado.
