@echo off
if exist "examples\%~1.q" (
    .\build\q.exe "examples\%~1.q"
) else (
    .\build\q.exe "examples\%~1"
)