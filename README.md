# Phishing académico – Russell Madariaga

## 📘 Descripción

Este proyecto es una simulación académica de un sitio de phishing, creado con fines educativos para la materia de Ciberseguridad. No se recolectan credenciales reales ni se usan marcas registradas.

El sitio simula un login básico con una alerta clara de que es una **simulación académica**. Se guarda localmente la siguiente información:

- Correo electrónico (ficticio)
- Contraseña (de prueba)
- User Agent del navegador
- IP local (127.0.0.1 en entorno local)
- Timestamp
- Cookie de demostración
- Geolocalización (si el usuario acepta)

## ⚙️ Cómo ejecutar

1. Clona el repositorio
2. Instala Flask: `pip install -r requirements.txt`
3. Ejecuta con: `python app.py`
4. Abre en tu navegador: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## ⚠️ Ética y límites

- Este proyecto **no utiliza credenciales reales**.
- No se imita ningún servicio real.
- Los datos recolectados son simulados y se guardan en local (SQLite).
- Se usa solo para fines académicos, no debe compartirse como ataque real.

## 📸 Capturas

<img width="606" height="365" alt="Captura de pantalla 2025-08-30 161747" src="https://github.com/user-attachments/assets/a27bc88e-2da7-4e81-a2b3-9eda6fc9d65a" />

<img width="1015" height="480" alt="Captura de pantalla 2025-08-30 161726" src="https://github.com/user-attachments/assets/969f3d7f-eabe-4dbf-90a9-b15310a1223c" />


