@echo off
FOR /F "tokens=2 delims= " %A in ('2^>NUL NSLOOKUP "8.8.8.8" ^| FINDSTR /C:"Name:"') do @ECHO %A
pause