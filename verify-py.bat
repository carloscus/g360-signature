@echo off
chcp 65001 >nul
echo ========================================
echo  g360-signature - Verificador Python
echo ========================================
echo.

if not exist .venv\Scripts\python.exe (
    echo    Creando venv con uv...
    call uv venv
    call uv pip install flet
    echo.
)

echo [1/3] Verificando sintaxis de g360_signature.py...
.venv\Scripts\python.exe -m py_compile g360_flet\g360_signature.py
if %errorlevel% neq 0 (
    echo    ERROR: g360_flet\g360_signature.py tiene errores de sintaxis
    set HAS_ERROR=1
) else (
    echo    OK
)

echo [2/3] Verificando sintaxis de flet_example.py...
.venv\Scripts\python.exe -m py_compile flet_example.py
if %errorlevel% neq 0 (
    echo    ERROR: flet_example.py tiene errores de sintaxis
    set HAS_ERROR=1
) else (
    echo    OK
)

echo [3/3] Verificando importacion del modulo...
.venv\Scripts\python.exe -c "import sys; sys.path.insert(0, '.'); from g360_flet.g360_signature import G360Signature, g360_own, g360_powered, g360_footer; print('    OK - Funciones: G360Signature, g360_own, g360_powered, g360_footer')"
if %errorlevel% neq 0 (
    echo    ERROR: No se pudo importar el modulo
    set HAS_ERROR=1
)

echo.
echo ========================================
if defined HAS_ERROR (
    echo  RESULTADO: Hay errores
) else (
    echo  RESULTADO: Todo correcto
)
echo ========================================
echo.
pause
