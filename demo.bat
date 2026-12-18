@echo off
cd /d "%~dp0"
if not exist out mkdir out
echo === Stage 1: fields ===
call run.bat -i examples\spec.json -o out\spec.bin --fields || exit /b 1
echo === Stage 2: binary ===
call run.bat -i examples\spec.json -o out\spec.bin -t || exit /b 1
echo === Stage 3: array copy ===
call run.bat -i examples\copy.json -o out\copy.bin || exit /b 1
python -m src.interpreter -i out\copy.bin -o out\copy.xml --start 110 --end 112 || exit /b 1
type out\copy.xml
echo.
echo === Stage 4: rotate left ===
call run.bat -i examples\rotate.json -o out\rotate.bin || exit /b 1
python -m src.interpreter -i out\rotate.bin -o out\rotate.xml --start 100 --end 101 || exit /b 1
type out\rotate.xml
echo.
echo === Stage 5: three vectors ===
for %%N in (1 2 3) do (
    call run.bat -i examples\vector%%N.json -o out\vector%%N.bin || exit /b 1
    python -m src.interpreter -i out\vector%%N.bin -o out\vector%%N.xml --start 160 --end 169 || exit /b 1
    type out\vector%%N.xml
    echo.
)
python -m unittest discover -s tests -v
