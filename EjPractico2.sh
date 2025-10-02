#!/bin/bash

# Nombre del proyecto o directorio
project_name=${1:-"TP2-IDS"}

# Verificar Python
if python3 --version >/dev/null 2>&1; then
    echo "✅ Python está instalado"
else
    echo "⚠️ Python no encontrado. Instalando..."
    sudo apt install -y python3
fi

# Verificar pip
if pip3 --version >/dev/null 2>&1; then
    echo "✅ Pip está instalado"
else
    echo "⚠️ Pip no encontrado. Instalando..."
    sudo apt install -y python3-pip
fi

# Instalar venv si no está
sudo apt install -y python3-venv

# Crear directorio del proyecto si no existe
mkdir -p "$project_name"
cd "$project_name" || { echo "❌ No se pudo acceder a $project_name"; exit 1; }

# Crear entorno virtual
if [ ! -d ".venv" ]; then
    echo "📦 Creando entorno virtual en .venv"
    python3 -m venv .venv
else
    echo "✅ Entorno virtual ya existe en .venv"
fi

# Activar entorno virtual
echo "🚀 Activando entorno virtual"
source .venv/bin/activate

# Crear estructura de carpetas
mkdir -p static/css static/images templates

# Crear app.py vacío si no existe
if [ ! -f app.py ]; then
    touch app.py
    echo "📄 app.py creado"
else
    echo "✅ app.py ya existe"
fi

# Crear requirements.txt
if [ ! -f requirements.txt ]; then
    cat <<EOL > requirements.txt
Flask
Flask-Mail
python-dotenv
Werkzeug
EOL
    echo "📄 requirements.txt creado con dependencias básicas"
else
    echo "✅ requirements.txt ya existe"
fi

# Instalar dependencias
echo "📦 Instalando dependencias del proyecto..."
pip install -r requirements.txt

echo "✅ Proyecto '$project_name' listo"
echo "👉 Activá el entorno con: source .venv/bin/activate"
echo "👉 Salí del entorno con: deactivate"