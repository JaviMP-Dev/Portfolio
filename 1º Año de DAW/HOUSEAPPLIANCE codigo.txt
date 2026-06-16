@echo off
title HOUSEAPPLIANCE
setlocal enabledelayedexpansion
:moddatos
color F0
set accion=0
set mejora=NO
set tost=1
set lavado=0
set calent=0
set congel=0
set recib=0
set ultelect=0
set chip=0
set gastoTotal=0

set carener1=ON
set carest1=APAGAR
set cartemp1=3
set carlimp1=6
set cargasto1=1

set carener2=OFF
set carest2=ENCENDER
set carlav2=3
set carmanten2=6
set cargasto2=0

set carener3=OFF
set carest3=ENCENDER
set cartemp3=3
set carmanten3=6
set cargasto3=0

set carener4=OFF
set carest4=ENCENDER
set cartemp4=6
set carmanten4=6
set cargasto4=0

set estham=3
set estsalud=5
set estaccio=5
set estaseo=3
set estdelay=0

set objtostada=5
set objlimpiador=5
set objgas=3
set objhelado=2
set objdinero=100

set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
set mejoracasa=1
set preciomejora=500

:modintro
cls
echo.

echo                          WWWWNNNNNNNWWWW           
echo                     WWWNNNNNX0kdoxO0XNNNNNWW       
echo                 WWWNNNNX0OOxoc;.',;ldxkO0XXNNWWW   
echo             WWWNNNXX0kxoc:;;,'. .;loc;,;:ld0XNNNW  
echo          WWNNNXKOkxo:;;,'.'',:::::;'..'cox0XNNNNW  
echo      WWWWNNNKxlc;;,,..';:ccccc:,',,:lxOXNNNNNXNNW  
echo     WNNNNNNNX0ko:,',;::::;;,'';:ok0XXXXXXXXXXXXNW  
echo    WWNNNNXNNNNXNX0kxdc,.',:clxOKXXXKKKKXXXXXXXXNW  
echo    WNNNKkoodk0XXNXXXXKOkxO0KXXXXKKKKKKXXXXXXXXXXW  
echo    WNNN0oc:;:xXNNNXXNNNXXXXXKKKKKKKKKXXXXXXXXXXXW  
echo    WNNNXOxxoo0NXXXXXXXXXKKKKKKKKKKXXXXXXXXXXXXXXW  
echo    WNNNX00K0k0NXXK0OOO0KKKKKKKKKKKKXXXXXXXXXXXXXW  
echo    ================================              
echo                     HOUSEAPPLIANCE
echo                    ==============================
echo    WNNNX00K0k0NXXK0kkO0KKKKKKKKKKKKXXXXXXXXXXXXXW  
echo    WNNNX00KKk0XXXK0kkO0KKKKKKKKKKXXXXXXXXKXXKXXXN  
echo    WNXNXK0KXKKXXXK0kkO0KKKKKKKKKKKKKXXKKKKKKK0kON  
echo    WNXXXXXXXNXXXXK0kkO0KKKKKKKKKKKKKKKKKKKOOkxkN   
echo    WXXXXXKKXXXXXXK0kkO0KKKKKKKKKKKKKKK0OOO0XWWW    
echo    WXXX0xlcdKKXXXK0kxO0KKKKKKKKKKKK0OkO0XW         
echo    WXxlcc;.'dkOKKKOkxO0KKKKKKKKK0OOO0XW            
echo      XkkkolokxxKKKOkxk0K0K0KK0kOOKXW               
echo         WW WNNXKKKOkxk0KKOOkkO0NW                  
echo               WN0OOkkkOxxOOKN                      
echo                 Xd:,,;cdKW                         
echo                  Xxc:dKW                           
echo.

echo      ==========================================
echo         Creado por: Javier Martinez Panadero
echo      ==========================================
echo.
set /p accion=Pulsa ENTER para continuar.
goto modinicio

:modinicio
cls
set accion=0

echo             ===================
echo                  1.TUTORIAL
echo             ===================

echo             ===================
echo                   2.JUGAR
echo             ===================

set /p accion=Elige una opcion.
if %accion%==1 goto modtutorial
if %accion%==2 goto modjugar

goto modinicio

:modtutorial
cls
set accion=0
echo             ===================
echo                    INDICE
echo             ===================
echo.
echo              1.Estadisticas
echo.
echo              2.Electrodomesticos
echo.
echo              3.Ganar y Perder
echo.
echo              4.Volver
echo.
set /p accion=Elige una opcion.
if %accion%==1 goto modinfoestadisticas
if %accion%==2 goto modinfotostadora
if %accion%==3 goto modganarperder
if %accion%==4 (
   if %ultelect%==0 (
	 goto moddatos
   )
)
if %accion%==4 (
   if %ultelect%==1 (
	goto modtostadora
   )
)
if %accion%==4 (
   if %ultelect%==2 (
	goto modlavado
   )
)
if %accion%==4 (
   if %ultelect%==3 (
	goto modcaldera
   )
)
if %accion%==4 (
   if %ultelect%==4 (
	goto modcongel
   )
)
goto modtutorial

:modinfoestadisticas
cls
set accion=0
echo.
echo.
echo -MEJORA. Indica que se cumples las caracteristicas necesarias para evolucionar.
echo.
echo -ENERGIA. Indica el estado en el que se encuentra el electrodomestico selecionado.
echo.
echo -TEMPERATURA. Indica la temperatura del electrodomestico selecionado.
echo               Decrece en parte al final del dia si el electrodomestico esta apagado.
echo.
echo -LIMPIEZA. Indica la sanidad de la tostadora, evita COCINAR si esta a 0.
echo.
echo -MANTENIMIENTO. Indica la condicion del electrodomestico, si llega a 0 a de arreglarse.
echo.
echo -ASEO. Indica la limpieza del personaje, y multiplica el sueldo recibido al trabajar.
echo        Decrece al final del dia.
echo.
echo -HAMBRE. Indica cuanta necesidad tiene el personaje de comer, si llega a 0 perderas SALUD.
echo          Decrece al final del dia.
echo.
echo -ACCIONES. Indica la cantidad ACCIONES que puede desarrollar el personaje, al llegar a 0 se acaba el dia.
echo            Se restauran en parte al empezar el dia.
echo.
echo -SALUD. Indica la vida del  personaje, si llega a 0 se perecera.
echo.
echo -FUSIBLES. Indica la capacidad maxima que pueden soportar los electrodomesticos de manera simultanea.

echo.
set /p accion=Pulsa para volver.
goto modtutorial

:modinfotostadora
cls
set accion=0
echo                    -Tostadora-
echo             Electrodomestico principal
echo.
echo Permite comer y regenerar el hambre.
echo Consume TOSTADA y debes de limpiarla para evitar intoxicaciones. 
echo Se ha de comprar en la tienda despues de hacer una evolucion.
echo Mientras este encendida sumara su energia a la general que soportan los FUSIBLES.
echo.
echo Funciones especiales:
echo COCINAR. Aumenta la TEMPERATURA y aumenta el HAMBRE.
echo APAGAR. Reduce la TEMPERATURA, por cada dia pasado sigue decreciendo.
echo.
echo                          WWWWNNNNNNNWWWW           
echo                     WWWNNNNNX0kdoxO0XNNNNNWW       
echo                 WWWNNNNX0OOxoc;.',;ldxkO0XXNNWWW   
echo             WWWNNNXX0kxoc:;;,'. .;loc;,;:ld0XNNNW  
echo          WWNNNXKOkxo:;;,'.'',:::::;'..'cox0XNNNNW  
echo      WWWWNNNKxlc;;,,..';:ccccc:,',,:lxOXNNNNNXNNW  
echo     WNNNNNNNX0ko:,',;::::;;,'';:ok0XXXXXXXXXXXXNW  
echo    WWNNNNXNNNNXNX0kxdc,.',:clxOKXXXKKKKXXXXXXXXNW  
echo    WNNNKkoodk0XXNXXXXKOkxO0KXXXXKKKKKKXXXXXXXXXXW  
echo    WNNN0oc:;:xXNNNXXNNNXXXXXKKKKKKKKKXXXXXXXXXXXW  
echo    WNNNXOxxoo0NXXXXXXXXXKKKKKKKKKKXXXXXXXXXXXXXXW  
echo    WNNNX00K0k0NXXK0OOO0KKKKKKKKKKKKXXXXXXXXXXXXXW  
echo    WNNNX00K0k0NXXK0kkO0KKKKKKKKKKKKXXXXXXXXXXXXXW  
echo    WNNNX00KKk0XXXK0kkO0KKKKKKKKKKXXXXXXXXKXXKXXXN  
echo    WNXNXK0KXKKXXXK0kkO0KKKKKKKKKKKKKXXKKKKKKK0kON  
echo    WNXXXXXXXNXXXXK0kkO0KKKKKKKKKKKKKKKKKKKOOkxkN   
echo    WXXXXXKKXXXXXXK0kkO0KKKKKKKKKKKKKKK0OOO0XWWW    
echo    WXXX0xlcdKKXXXK0kxO0KKKKKKKKKKKK0OkO0XW         
echo    WXxlcc;.'dkOKKKOkxO0KKKKKKKKK0OOO0XW            
echo      XkkkolokxxKKKOkxk0K0K0KK0kOOKXW               
echo         WW WNNXKKKOkxk0KKOOkkO0NW                  
echo               WN0OOkkkOxxOOKN                      
echo                 Xd:,,;cdKW                         
echo                  Xxc:dKW                           
echo.
echo                       ============    ===============
echo                         2.VOLVER        3.SIGUIENTE
echo                       ============    ===============
echo.
set /p accion=Elige una opcion. 

if !accion!==2 (
	goto modtutorial
)
if !accion!==3 (
	goto modinfocaldera
) 

goto modinfotostadora


:modinfocaldera
cls
set accion=0
echo                     -Caldera-
echo            Electrodomestico evolucionado
echo.
echo Permite que el personaje se de un bano, lo que recarga
echo y aumenta las ACCIONES totales disponibles ese dia. 
echo Consume GAS y ha de hacerse mantenimientos para evitar la rotura.
echo Mientras este encendida sumara su energia a la general que soportan los FUSIBLES.
echo.
echo Para conseguir la evolucion:
echo Se debe aumentar al maximo la TEMPERATURA de la TOSTADORA.
echo Se ha de tener comprado un CHIP DE MEJORA.
echo.
echo Funciones especiales:
echo CALENTAR. Aumenta las ACCIONES totales de 5 a 8, una por dia.
echo.
echo                   WWW                              
echo               WNXKKXWWWWWWWWWWWWWWW                
echo              N0OOO0XWNNNNNNNNNNNNNNNNWW            
echo             WKOOOO0XNNNNNNNNNNNNNNNNNNW            
echo             WXOOOO0XWNNNNNNNNNNNNNNNNNW            
echo             WXOOOO0XWNNWNNNNNNNNNNNNNNW            
echo             WXOOOO0NWWWWNNNNNNNNNNNNNNW            
echo             WXO000KNWWWWNWWNNNNNNNNNNNW            
echo             WXOO00KNWWWWNWWNNNNNNNNNNNW            
echo             WXOO00KNWWWWNNNNNNNNNNNNNNW            
echo             WKOOO0KNWWWWNNNNNNNNNNNNNNW            
echo             WKOOOO0NWWWNNNNNNNNNNNNNNNW            
echo             WKOOOO0XWNNNNNNNNNNNNNNNNNW            
echo             WKOOOO0XWNNNNNNNNNNNNNNNNNW            
echo             WKOOOO0XNNNNNNNNNNNNNNNNNNW            
echo             WKOOOO0XNNNNNNNNNxdKNNNNNNW            
echo             WKOOOO0XNNNNNNNNNkxXNNNNXXW            
echo             WKOOOO0XNKKK00K00KK000OOO0N            
echo             WKOOOO0XKOkOkkkOOkkkkkdldON            
echo             WKOOOO0XKOkkO000OkxxkkkOO0N            
echo              WXK0OOKKOO0KKKKKKKXXXNNNNW            
echo                 WNXXNNNNNNWWWWWW                   
echo.
echo      =============    ============    ===============
echo       1.ANTERIOR        2.VOLVER        3.SIGUIENTE
echo      =============    ============    ===============
echo.
set /p accion=Elige una opcion. 

if !accion!==1 (
	goto modinfotostadora
)
if !accion!==2 (
	goto modtutorial
)
if !accion!==3 (
	goto modinfolavadora
)
goto modinfocaldera


:modinfolavadora
cls
set accion=0
echo                     -Lavadora-
echo            Electrodomestico evolucionado
echo Permite que el personaje lave la ropa lo que mejora su ASEO.
echo El aumento de ASEO da un multiplicador en el sueldo recibido.
echo Consume LIMPIADOR y ha de hacerse mantenimientos para evitar la rotura.
echo Mientras este encendida sumara su energia a la general que soportan los FUSIBLES.
echo.
echo Para conseguir la evolucion:
echo Se debe aumentar al maximo la LIMPIEZA de la TOSTADORA.
echo Se ha de tener comprado un CHIP DE MEJORA.
echo.
echo Funciones especiales:
echo LAVAR. Restaura el ASEO a 3.
echo.
echo            WWNNWWWWWWWWWWWWWWWWWWWWWWWWWW          
echo         WNNXXXNNX000K0OOXNNXXKKXNNKO00KKKXW        
echo        NKKKKXXNWWXKXXKOOXWNNKkkKXWO;;;::;xWW       
echo        NKKKKXXNWWWWWWWWWWWWWNXKNWWXkkxxxxOWW       
echo        NKKKKXXNWWWWWWWWXXNNNXXXNNWWWWW WWWWW       
echo        NKKKKKXNWFFWNXXX0xdolcloodxKWFFFFWWWW       
echo        NKKKKKXNWFFWXKXOl:;;::::cc:;;lOWWWWWW       
echo        NKKKKKXNWFWKKXd;:cccloollcccc;,dXWWWW       
echo        NKKKKXXNWWXKXd;llclodxxxxoooll:'dN WW       
echo        NKKKKKXNWN0KK::olodxkOOkkdoxdll,;0 WW       
echo        NKKKKKXNWN0X0;:kkxddoodxxolxdoc',O WW       
echo        NK0KKKXNWW0KXc'locoooc::clcloo;.:K WW       
echo        NK00KKKNWWXKN0;'coooolc:lddol,.'xWWWW       
echo        N000KKKNWWWXKX0:';oddolcloc,..,xNWWWW       
echo        N000KKKNWWWWNKKKkc;,;:ccc;'';dKWWWWWW       
echo        N000KKKXWWWWWWXKKK0Okkxxxxk0XWWWWWWWW       
echo        N0000KKNWWWWWWWWWXXXXXXNNNNWWWWWWWWWW       
echo        N0000KKXWWWWWWWWWWWWWWWWWWWWWWWWNWWWW       
echo        X0000KKXWWWWWWWWWWWWWWWWWWWWWWWWWWWWW       
echo        X0000KKXWWWWWWWWWWWWWWWWWWWWWWWWWWWNW       
echo        XkxO0KKXWWWWWWWWWWWWWWWWWWWWWWWWWWWWW       
echo        WKkxddxOK00000OOOOOOOOOOOOOOOOOOOO0KN       
echo            N0OOOkOOOOOO000000KKKKKXXXXNNNWW        
echo.
echo      =============    ============    ===============
echo       1.ANTERIOR        2.VOLVER        3.SIGUIENTE
echo      =============    ============    ===============
echo.
set /p accion=Elige una opcion. 

if !accion!==1 (
	goto modinfocaldera
)
if !accion!==2 (
	goto modtutorial
)
if !accion!==3 (
	goto modinfocongelador
) 

goto modinfolavadora


:modinfocongelador
cls
set accion=0
echo                       -Congelador-
echo              Electrodomestico evolucionado
echo Permite recuperar SALUD, sin embargo no recupera HAMBRE.
echo La SALUD pude perderse por intoxicacion o con el HAMBRE a 0 por dia.
echo Consume HELADO, puede provocarse roturas y la perdida de todos los HELADO almacenados
echo por cada dia que pase apagado, ha de hacerse mantenimiento si ya ha ocurrido la rotura.
echo Mientras este encendida sumara su energia a la general que soportan los FUSIBLES.
echo.
echo Para conseguir la evolucion:
echo Se debe reducir a minimo la TEMPERATURA de la TOSTADORA.
echo Se ha de tener comprado un CHIP DE MEJORA.
echo.
echo Funciones especiales:
echo HELADO. Restaura un nivel de SALUD al personaje en caso de faltarle alguno.
echo.
echo         WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW 
echo        NKXNNNNNNNNNNNNNNNNNNNNNNXNNNNNNNNNNNNNNNXNW  
echo      WN0O0KKXXXXKXXXXXKKKKKKKKXXXXXXXXXXXXXXXXKXNW   
echo     WX000KKKKKKKKKKKKKKKKKKKKKXXXXXXXXXXXXXXXXNW     
echo    WX00KKKKKKKKKKKKKKKKKKKKKKKXXXXXXXXXKKXNNNW       
echo    WK0K00XXXXXXXXXXXNNXXNNNNNNNNNNNNNNNXXNXNNWW      
echo    WXXX00XNNNNNXXXXXXXXXXXXXXXXXXXXXXXXX0OOO0KKXNWW  
echo    WK0KKKKK000000000000000KKKKKKKKXXNNXKKKKKKXNNNNNW 
echo    WK00KKKKKKKKXXXXXXXXXNNNNNNNNWWWWWWWNNWWWWWWWWWWW 
echo    WX0000KXNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNWWWWWWWW 
echo    WXO000KXNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNWWWNNW 
echo    WXO000KXNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNW 
echo    XO0000XNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNWW 
echo     XO0000XNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNW 
echo     XOO000XNXXNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNW 
echo     XOO000XXXXXXXXXXXXXXXXNNNNNXXNNNNNNNNNNNNNNNNNNW 
echo     XOO0O0KXXXXXXXXXXXXXXXXXXXXXXXXXXXXNNNNNNNNNNNNW 
echo     XOOOO0KXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXNNNNNNNNXN 
echo     XOOOO0KXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXNXXKXXN 
echo     XOOOO0KXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXK0KXN 
echo      XOOOOKXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXKKXXW 
echo       N0kOKXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXNNNNNNKXWW  
echo        N0OKXXXXXXXXXXXXXXXXXXXNNNNNWWWWW             
echo         WK0KKXXXXNNNNNWWWWW                          
echo.
echo      =============    ============
echo       1.ANTERIOR        2.VOLVER  
echo      =============    ============
echo.
set /p accion=Elige una opcion. 

if !accion!==1 (
	goto modinfolavadora
)
if !accion!==2 (
	goto modtutorial
)

goto modinfocongelador

:modganarperder
cls
echo                             -GANAR-
echo El objetivo del juego es conseguir mejorar la casa a nivel maximo
echo (4 Fusibles maximos).
echo.
echo                             -APAGON-
echo Si se usa un electrodomestico mientras se supera los fusibles maximos,
echo se provocara que salten y desarrollen un apagon, dando como resultado
echo que se deba volver a encenderlos individualmente cada uno.
echo El aumento de capacidad se desarrolla al comprar las mejoras de la casa.
echo.
echo                             -PERDER-
echo Se concibe perder si tu salud total llega a 0, para evitarlo impide que tu HAMBRE
echo se reduzca a menos de 1 y utilizar la TOSTADORA si su limpieza es menor de 1.
echo En caso de perder SALUD puedes aumentarla consumiendo HELADO.
echo.

set /p accion=Pulsa para volver.
goto modtutorial

:modjugar
cls
set accion=0
echo             ===============================
echo                 1.NORMAL( Exp.recomendada)
echo             ===============================
echo.

echo             =======================
echo                 2.Personalizada
echo             =======================
echo.

set /p accion=Elige el modo de juego.
if %accion%==1 goto modelector
if %accion%==2 goto modpersonalizada
goto modjugar

:modpersonalizada
cls
set accion=0
echo.
echo 1.Cantidad de Dinero
echo ===================================
echo.
echo 2.Cantidad de Tostada
echo ===================================
echo.
echo 3.Cantidad de Limpiador
echo ===================================
echo.
echo 4.Cantidad de Gas
echo ===================================
echo.
echo 5.Cantidad de Helado
echo ===================================
echo.
if %lavado%==0 (
echo 6.Desbloquear Lavadora
echo ===================================
echo.
)
if %calent%==0 (
echo 7.Desbloquear Caldera
echo ===================================
echo.
)
if %congel%==0 (
echo 8.Desbloquear Congelador
echo ===================================
echo.
)
echo 9.Jugar
echo ===================================
echo.

echo 10.Volver atras y restaurar cambios
echo ===================================
echo.

set /p accion=Que modificar.
if %accion%==1 (
echo Cuanto quieres?
set /p objdinero=
if !objdinero! GEQ 1000001 (
echo Cantidad maxima permitida 1000000
echo reduciendo a esa cantidad.
set objdinero=1000000
timeout /t 2 > nul
)
goto modpersonalizada
)
if %accion%==2 (
echo Cuanto quieres?
set /p objtostada=
if !objtostada! GEQ 1000001 (
echo Cantidad maxima permitida 1000000
echo reduciendo a esa cantidad.
set objtostada=1000000
timeout /t 2 > nul
)
goto modpersonalizada
)
if %accion%==3 (
echo Cuanto quieres?
set /p objlimpiador=
if !objlimpiador! GEQ 1000001 (
echo Cantidad maxima permitida 1000000
echo reduciendo a esa cantidad.
set objlimpiador=1000000
timeout /t 2 > nul
)
goto modpersonalizada
)
if %accion%==4 (
echo Cuanto quieres?
set /p objgas=
if !objgas! GEQ 1000001 (
echo Cantidad maxima permitida 1000000
echo reduciendo a esa cantidad.
set objgas=1000000
timeout /t 2 > nul
)
goto modpersonalizada
)
if %accion%==5 (
echo Cuanto quieres?
set /p objhelado=
if !objhelado! GEQ 1000001 (
echo Cantidad maxima permitida 1000000
echo reduciendo a esa cantidad.
set objhelado=1000000
timeout /t 2 > nul
)
goto modpersonalizada
)
if %accion%==6 (
echo Lavadora desbloqueada
set lavado=1
set carener2=ON
set carest2=APAGAR
set carlav2=3
set carmanten2=3
set cargasto2=1
set /p accion=
goto modpersonalizada
)
if %accion%==7 (
echo Caldera desbloqueada
set calent=1
set carener3=ON
set carest3=APAGAR
set cartemp3=3
set carmanten3=3
set cargasto3=1
set /p accion=
goto modpersonalizada
)
if %accion%==8 (
echo Congelador desbloqueado
set congel=1
set carener4=ON
set carest4=APAGAR
set cartemp4=6
set carmanten4=1
set cargasto4=1
set /p accion=
goto modpersonalizada
)
set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
if %accion%==9 (
goto modelector
)
if %accion%==10 (
set mejora=NO
set tost=1
set lavado=0
set calent=0
set congel=0
set recib=0
set ultelect=0
set chip=0
set gastoTotal=0

set carener1=ON
set carest1=APAGAR
set cartemp1=3
set carlimp1=6
set cargasto1=1

set carener2=OFF
set carest2=ENCENDER
set carlav2=3
set carmanten2=6
set cargasto2=0

set carener3=OFF
set carest3=ENCENDER
set cartemp3=3
set carmanten3=6
set cargasto3=0

set carener4=OFF
set carest4=ENCENDER
set cartemp4=6
set carmanten4=6
set cargasto4=0

set estham=3
set estsalud=5
set estaccio=5
set estaseo=3
set estdelay=0

set objtostada=5
set objlimpiador=5
set objgas=3
set objhelado=2
set objdinero=100

set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
set mejoracasa=1
set preciomejora=500
goto modjugar
)
goto modpersonalizada

:modelector
cls
set accion=0
if %tost%==1 (
    echo             ===================
    echo                 1.TOSTADORA
    echo             ===================
)

if %lavado%==1 (
    echo             ===================
    echo                 2.LAVADORA
    echo             ===================
)

if %calent%==1 (
    echo             ===================
    echo                  3.CALDERA
    echo             ===================
)
if %congel%==1 (
    echo             ===================
    echo                 4.CONGELADOR
    echo             ===================
)
if %tost%==1 (
    echo             ===================
    echo                  5.MEJORA     
    echo             ===================
)
echo.
set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
set /p ultelect= Selecciona el electrodomestico.
if %ultelect%==1 (
  if %tost%==1 (
   goto modtostadora
  )
)
if %ultelect%==2 (
  if %lavado%==1 (
   goto modlavado
  )
)
if %ultelect%==3 (
  if %calent%==1 (
goto modcaldera
  )
)
if %ultelect%==4 (
  if %congel%==1 (
goto modcongel
  )
)
if %ultelect%==5 (
  if %tost%==1 (
goto modmejora
  )
)
goto modelector


:modgastos

if %estaccio% GEQ 1 (
	set /a estaccio=%estaccio%-1
)
if !estaccio!==0 (
	if !estaseo! GTR 0 (
		set estdelay=0
		set /a estaseo=%estaseo%-1
		set /a estham=%estham%-1
		if !estaseo!==0 (
			   	set estaseo=1
		)
		if !estham!==-1 (
			   	set estham=0 
		)
		if !carener1!==OFF (
		    if !cartemp1! GEQ 1 (
    			set /a cartemp1=!cartemp1!-1
		    )
    		)
		if !carener4!==OFF (
   			set /a carmanten4=!carmanten4!-1
		)
		if !carmanten4!==0 (
		cls
		echo Los helados del congelador se han derretido y danado, los has perdido.
		set objhelado=0
		set /p accion=Pulsa ENTER para continuar.
		)
	)
	echo Ya no puedes hacer nada mas hoy, vas a dormir.
	set estaccio=5
	set /p accion=Pulsa ENTER para continuar.
	if %estham% LSS 1 (
		set /a estsalud-=1
	)
)

if %estsalud% GEQ 1 (
if %ultelect%==1 (
  if %tost%==1 (
   goto modacciones1
  )
)
if %ultelect%==2 (
  if %lavado%==1 (
   goto modacciones2
  )
)
if %ultelect%==3 (
  if %calent%==1 (
goto modacciones3
  )
)
if %ultelect%==4 (
  if %congel%==1 (
goto modacciones4
  )
)
) else (
cls
color 0F
timeout /t 2 > nul
color F0
echo HAS MUERTO, vigila tu salud y vuelve a intentarlo.
set /p accion= Pulsa ENTER para empezar otra vez.
goto moddatos
)


:modtostadora
cls
set accion=0
if %carener1%==ON color F0
if %carener1%==OFF color 0F
if !lavado!==0 (
   if !tost!==1 (
      if !carlimp1! GEQ 5 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
if !calent!==0 (
   if !tost!==1 (
      if !cartemp1! GEQ 5 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
if !congel!==0 (
   if !tost!==1 (
      if !cartemp1! LEQ 1 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
echo     ==================        ===================
echo       1.Estadisticas              2.Acciones     
echo     ==================        ===================
echo.
echo                          WWWWNNNNNNNWWWW           
echo                     WWWNNNNNX0kdoxO0XNNNNNWW       
echo                 WWWNNNNX0OOxoc;.',;ldxkO0XXNNWWW   
echo             WWWNNNXX0kxoc:;;,'. .;loc;,;:ld0XNNNW  
echo          WWNNNXKOkxo:;;,'.'',:::::;'..'cox0XNNNNW  
echo      WWWWNNNKxlc;;,,..';:ccccc:,',,:lxOXNNNNNXNNW  
echo     WNNNNNNNX0ko:,',;::::;;,'';:ok0XXXXXXXXXXXXNW  
echo    WWNNNNXNNNNXNX0kxdc,.',:clxOKXXXKKKKXXXXXXXXNW  
echo    WNNNKkoodk0XXNXXXXKOkxO0KXXXXKKKKKKXXXXXXXXXXW  
echo    WNNN0oc:;:xXNNNXXNNNXXXXXKKKKKKKKKXXXXXXXXXXXW  
echo    WNNNXOxxoo0NXXXXXXXXXKKKKKKKKKKXXXXXXXXXXXXXXW  
echo    WNNNX00K0k0NXXK0OOO0KKKKKKKKKKKKXXXXXXXXXXXXXW  
echo    WNNNX00K0k0NXXK0kkO0KKKKKKKKKKKKXXXXXXXXXXXXXW  
echo    WNNNX00KKk0XXXK0kkO0KKKKKKKKKKXXXXXXXXKXXKXXXN  
echo    WNXNXK0KXKKXXXK0kkO0KKKKKKKKKKKKKXXKKKKKKK0kON  
echo    WNXXXXXXXNXXXXK0kkO0KKKKKKKKKKKKKKKKKKKOOkxkN   
echo    WXXXXXKKXXXXXXK0kkO0KKKKKKKKKKKKKKK0OOO0XWWW    
echo    WXXX0xlcdKKXXXK0kxO0KKKKKKKKKKKK0OkO0XW         
echo    WXxlcc;.'dkOKKKOkxO0KKKKKKKKK0OOO0XW            
echo      XkkkolokxxKKKOkxk0K0K0KK0kOOKXW               
echo         WW WNNXKKKOkxk0KKOOkkO0NW                  
echo               WN0OOkkkOxxOOKN                      
echo                 Xd:,,;cdKW                         
echo                  Xxc:dKW                           
echo.
echo     ==================        ===================
echo         3.Mochila             4.Electrodomesticos
echo     ==================        ===================
echo.
if !mejoracasa! NEQ 4 (
echo     ==================
echo         5.TUTORIAL    
echo     ==================
)
if !mejoracasa!==4 (
echo     ==================        ===================
echo         5.TUTORIAL              6.TERMINAR JUEGO
echo     ==================        ===================
)
set /p accion=Que quieres hacer? 

if %accion%==1 goto modestadisticas1
if %accion%==2 goto modacciones1
if %accion%==3 goto modmochila
if %accion%==4 goto modelector
if %accion%==5 goto modtutorial
if %accion%==6 (
   if %mejoracasa%==4 (
	goto modfinal
   )
)
goto modtostadora



:modlavado
cls
set accion=0
if %carener2%==ON color F0
if %carener2%==OFF color 0F
if !lavado!==0 (
   if !tost!==1 (
      if !carlimp1! GEQ 5 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
if !calent!==0 (
   if !tost!==1 (
      if !cartemp1! GEQ 5 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
if !congel!==0 (
   if !tost!==1 (
      if !cartemp1! LEQ 1 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
echo     ==================        ===================
echo       1.Estadisticas              2.Acciones     
echo     ==================        ===================
echo.
echo            WWNNWWWWWWWWWWWWWWWWWWWWWWWWWW          
echo         WNNXXXNNX000K0OOXNNXXKKXNNKO00KKKXW        
echo        NKKKKXXNWWXKXXKOOXWNNKkkKXWO;;;::;xWW       
echo        NKKKKXXNWWWWWWWWWWWWWNXKNWWXkkxxxxOWW       
echo        NKKKKXXNWWWWWWWWXXNNNXXXNNWWWWW WWWWW       
echo        NKKKKKXNWFFWNXXX0xdolcloodxKWFFFFWWWW       
echo        NKKKKKXNWFFWXKXOl:;;::::cc:;;lOWWWWWW       
echo        NKKKKKXNWFWKKXd;:cccloollcccc;,dXWWWW       
echo        NKKKKXXNWWXKXd;llclodxxxxoooll:'dN WW       
echo        NKKKKKXNWN0KK::olodxkOOkkdoxdll,;0 WW       
echo        NKKKKKXNWN0X0;:kkxddoodxxolxdoc',O WW       
echo        NK0KKKXNWW0KXc'locoooc::clcloo;.:K WW       
echo        NK00KKKNWWXKN0;'coooolc:lddol,.'xWWWW       
echo        N000KKKNWWWXKX0:';oddolcloc,..,xNWWWW       
echo        N000KKKNWWWWNKKKkc;,;:ccc;'';dKWWWWWW       
echo        N000KKKXWWWWWWXKKK0Okkxxxxk0XWWWWWWWW       
echo        N0000KKNWWWWWWWWWXXXXXXNNNNWWWWWWWWWW       
echo        N0000KKXWWWWWWWWWWWWWWWWWWWWWWWWNWWWW       
echo        X0000KKXWWWWWWWWWWWWWWWWWWWWWWWWWWWWW       
echo        X0000KKXWWWWWWWWWWWWWWWWWWWWWWWWWWWNW       
echo        XkxO0KKXWWWWWWWWWWWWWWWWWWWWWWWWWWWWW       
echo        WKkxddxOK00000OOOOOOOOOOOOOOOOOOOO0KN       
echo            N0OOOkOOOOOO000000KKKKKXXXXNNNWW        
echo.
echo     ==================        ===================
echo         3.Mochila             4.Electrodomesticos
echo     ==================        ===================
echo.
if !mejoracasa! NEQ 4 (
echo     ==================
echo         5.TUTORIAL    
echo     ==================
)
if !mejoracasa!==4 (
echo     ==================        ===================
echo         5.TUTORIAL              6.TERMINAR JUEGO
echo     ==================        ===================
)

set /p accion= Que quieres hacer?
if %accion%==1 goto modestadisticas2
if %accion%==2 goto modacciones2
if %accion%==3 goto modmochila
if %accion%==4 goto modelector
if %accion%==5 goto modtutorial
if %accion%==6 (
   if %mejoracasa%==4 (
	goto modfinal
   )
)
goto modlavado



:modcaldera
cls
set accion=0
if %carener3%==ON color F0
if %carener3%==OFF color 0F
if !lavado!==0 (
   if !tost!==1 (
      if !carlimp1! GEQ 5 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
if !calent!==0 (
   if !tost!==1 (
      if !cartemp1! GEQ 5 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
if !congel!==0 (
   if !tost!==1 (
      if !cartemp1! LEQ 1 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
echo     ==================        ===================
echo       1.Estadisticas              2.Acciones     
echo     ==================        ===================
echo.
echo                   WWW                              
echo               WNXKKXWWWWWWWWWWWWWWW                
echo              N0OOO0XWNNNNNNNNNNNNNNNNWW            
echo             WKOOOO0XNNNNNNNNNNNNNNNNNNW            
echo             WXOOOO0XWNNNNNNNNNNNNNNNNNW            
echo             WXOOOO0XWNNWNNNNNNNNNNNNNNW            
echo             WXOOOO0NWWWWNNNNNNNNNNNNNNW            
echo             WXO000KNWWWWNWWNNNNNNNNNNNW            
echo             WXOO00KNWWWWNWWNNNNNNNNNNNW            
echo             WXOO00KNWWWWNNNNNNNNNNNNNNW            
echo             WKOOO0KNWWWWNNNNNNNNNNNNNNW            
echo             WKOOOO0NWWWNNNNNNNNNNNNNNNW            
echo             WKOOOO0XWNNNNNNNNNNNNNNNNNW            
echo             WKOOOO0XWNNNNNNNNNNNNNNNNNW            
echo             WKOOOO0XNNNNNNNNNNNNNNNNNNW            
echo             WKOOOO0XNNNNNNNNNxdKNNNNNNW            
echo             WKOOOO0XNNNNNNNNNkxXNNNNXXW            
echo             WKOOOO0XNKKK00K00KK000OOO0N            
echo             WKOOOO0XKOkOkkkOOkkkkkdldON            
echo             WKOOOO0XKOkkO000OkxxkkkOO0N            
echo              WXK0OOKKOO0KKKKKKKXXXNNNNW            
echo                 WNXXNNNNNNWWWWWW                   
echo.
echo     ==================        ===================
echo         3.Mochila             4.Electrodomesticos
echo     ==================        ===================
echo.
if !mejoracasa! NEQ 4 (
echo     ==================
echo         5.TUTORIAL    
echo     ==================
)
if !mejoracasa!==4 (
echo     ==================        ===================
echo         5.TUTORIAL              6.TERMINAR JUEGO
echo     ==================        ===================
)

set /p accion= Que quieres hacer?
if %accion%==1 goto modestadisticas3
if %accion%==2 goto modacciones3
if %accion%==3 goto modmochila
if %accion%==4 goto modelector
if %accion%==5 goto modtutorial
if %accion%==6 (
   if %mejoracasa%==4 (
	goto modfinal
   )
)


goto modcaldera



:modcongel
cls
set accion=0
if %carener4%==ON color F0
if %carener4%==OFF color 0F
if !lavado!==0 (
   if !tost!==1 (
      if !carlimp1! GEQ 5 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
if !calent!==0 (
   if !tost!==1 (
      if !cartemp1! GEQ 5 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
if !congel!==0 (
   if !tost!==1 (
      if !cartemp1! LEQ 1 (
         if !chip!==1 (
	    set mejora=SI
	 )
      )
   ) else (
     set mejora=NO
   ) 
) else (
  set mejora=NO
)
echo     ==================        ===================
echo       1.Estadisticas              2.Acciones     
echo     ==================        ===================
echo.
echo         WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW 
echo        NKXNNNNNNNNNNNNNNNNNNNNNNXNNNNNNNNNNNNNNNXNW  
echo      WN0O0KKXXXXKXXXXXKKKKKKKKXXXXXXXXXXXXXXXXKXNW   
echo     WX000KKKKKKKKKKKKKKKKKKKKKXXXXXXXXXXXXXXXXNW     
echo    WX00KKKKKKKKKKKKKKKKKKKKKKKXXXXXXXXXKKXNNNW       
echo    WK0K00XXXXXXXXXXXNNXXNNNNNNNNNNNNNNNXXNXNNWW      
echo    WXXX00XNNNNNXXXXXXXXXXXXXXXXXXXXXXXXX0OOO0KKXNWW  
echo    WK0KKKKK000000000000000KKKKKKKKXXNNXKKKKKKXNNNNNW 
echo    WK00KKKKKKKKXXXXXXXXXNNNNNNNNWWWWWWWNNWWWWWWWWWWW 
echo    WX0000KXNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNWWWWWWWW 
echo    WXO000KXNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNWWWNNW 
echo    WXO000KXNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNW 
echo    XO0000XNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNWW 
echo     XO0000XNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNW 
echo     XOO000XNXXNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNW 
echo     XOO000XXXXXXXXXXXXXXXXNNNNNXXNNNNNNNNNNNNNNNNNNW 
echo     XOO0O0KXXXXXXXXXXXXXXXXXXXXXXXXXXXXNNNNNNNNNNNNW 
echo     XOOOO0KXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXNNNNNNNNXN 
echo     XOOOO0KXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXNXXKXXN 
echo     XOOOO0KXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXK0KXN 
echo      XOOOOKXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXKKXXW 
echo       N0kOKXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXNNNNNNKXWW  
echo        N0OKXXXXXXXXXXXXXXXXXXXNNNNNWWWWW             
echo         WK0KKXXXXNNNNNWWWWW                          
echo.
echo     ==================        ===================
echo         3.Mochila             4.Electrodomesticos
echo     ==================        ===================
echo.
if !mejoracasa! NEQ 4 (
echo     ==================
echo         5.TUTORIAL    
echo     ==================
)
if !mejoracasa!==4 (
echo     ==================        ===================
echo         5.TUTORIAL              6.TERMINAR JUEGO
echo     ==================        ===================
)
set /p accion=Que quieres hacer? 

if %accion%==1 goto modestadisticas4
if %accion%==2 goto modacciones4
if %accion%==3 goto modmochila
if %accion%==4 goto modelector
if %accion%==5 goto modtutorial
if %accion%==6 (
   if %mejoracasa%==4 (
	goto modfinal
   )
)
goto modcongel



:modestadisticas1
cls
set accion=0
echo                         ESTADISTICAS ELECTRODOMESTICO
echo                      ===================================
echo.
echo             ===================              ===================
echo                 MEJORA: %mejora%                       ENERGIA: %carener1%
echo             ===================              ===================
echo             ===================              ===================
echo                TEMPERATURA %cartemp1%                     LIMPIEZA  %carlimp1%
echo             ===================              ===================
echo.
echo                             ===================
echo                                FUSIBLES %sumagasto% / %mejoracasa%
echo                             ===================
echo.
echo             ====================================================
echo.
echo                             ESTADISTICAS PERSONA
echo                          ==========================
echo             ===================              ===================
echo                  HAMBRE %estham%                         ACCIONES  %estaccio%
echo             ===================              ===================
echo.
echo             ===================              ===================
echo                   ASEO %estaseo%                           SALUD  %estsalud%
echo             ===================              ===================
echo.

set /p accion= Pulsa ENTER para volver.
goto modtostadora

:modestadisticas2
cls
set accion=0
echo                         ESTADISTICAS ELECTRODOMESTICO
echo                      ===================================
echo.
echo             ===================              ===================
echo                 MEJORA: %mejora%                       ENERGIA: %carener2%
echo             ===================              ===================
echo.
echo             ===================
echo              MANTENIMIENTO  %carmanten2%
echo             ===================
echo.
echo                             ===================
echo                                FUSIBLES %sumagasto% / %mejoracasa%
echo                             ===================
echo.
echo             ====================================================
echo.
echo                             ESTADISTICAS PERSONA
echo                          ==========================
echo             ===================              ===================
echo                  HAMBRE %estham%                         ACCIONES  %estaccio%
echo             ===================              ===================
echo.
echo             ===================              ===================
echo                   ASEO %estaseo%                           SALUD  %estsalud%
echo             ===================              ===================
echo.

set /p accion= Pulsa ENTER para volver.
goto modlavado

:modestadisticas3
cls
set accion=0
echo                         ESTADISTICAS ELECTRODOMESTICO
echo                      ===================================
echo.
echo             ===================              ===================
echo                 MEJORA: %mejora%                       ENERGIA: %carener3%
echo             ===================              ===================
echo.
echo             ===================              ===================
echo                TEMPERATURA %carcalent3%                   MANTENIMIENTO  %carmanten3%
echo             ===================              ===================
echo.
echo                             ===================
echo                                FUSIBLES %sumagasto% / %mejoracasa%
echo                             ===================
echo.
echo             ====================================================
echo.
echo                             ESTADISTICAS PERSONA
echo                          ==========================
echo             ===================              ===================
echo                  HAMBRE %estham%                         ACCIONES  %estaccio%
echo             ===================              ===================
echo.
echo             ===================              ===================
echo                   ASEO %estaseo%                           SALUD  %estsalud%
echo             ===================              ===================
echo.

set /p accion= Pulsa ENTER para volver.
goto modcaldera

:modestadisticas4
cls
set accion=0
echo                         ESTADISTICAS ELECTRODOMESTICO
echo                      ===================================
echo.
echo             ===================              ===================
echo                 MEJORA: %mejora%                       ENERGIA: %carener4%
echo             ===================              ===================
echo.
echo             ===================
echo              MANTENIMIENTO  %carmanten4%
echo             ===================
echo.
echo                             ===================
echo                                FUSIBLES %sumagasto% / %mejoracasa%
echo                             ===================
echo.
echo             ====================================================
echo.
echo                             ESTADISTICAS PERSONA
echo                          ==========================
echo             ===================              ===================
echo                  HAMBRE %estham%                         ACCIONES  %estaccio%
echo             ===================              ===================
echo.
echo             ===================              ===================
echo                   ASEO %estaseo%                           SALUD  %estsalud%
echo             ===================              ===================
echo.

set /p accion= Pulsa ENTER para volver.
goto modcongel

:modacciones1
cls
set accion=0
echo             ===================              ===================
echo                   1.%carest1%                        2.COCINAR
echo             ===================              ===================
echo.


echo             ===================              ===================
echo                  3.LIMPIEZA                       4.COMPRAR
echo             ===================              ===================
echo.


echo             ===================              ===================
echo                 5.TRABAJAR                        6.VOLVER
echo             ===================              ===================
echo.

set /p accion= Que quieres hacer?
if %accion%==1 goto modswitch1
if %accion%==2 goto modcocinar
if %accion%==3 goto modlimpieza
if %accion%==4 goto modtienda
if %accion%==5 goto modtrabajar
if %accion%==6 goto modtostadora

goto modacciones1

:modacciones2
cls
set accion=0
echo             ===================              ===================
echo                   1.%carest2%                        2.LAVAR
echo             ===================              ===================
echo.


echo             ===================              ===================
echo               3.MANTENIMIENTO                      4.COMPRAR
echo             ===================              ===================
echo.


echo             ===================              ===================
echo                 5.TRABAJAR                        6.VOLVER
echo             ===================              ===================
echo.

set /p accion= Que quieres hacer?
if %accion%==1 goto modswitch2
if %accion%==2 goto modlavar
if %accion%==3 goto modmantenimiento2
if %accion%==4 goto modtienda
if %accion%==5 goto modtrabajar
if %accion%==6 goto modlavado

goto modacciones2

:modacciones3
cls
set accion=0
echo             ===================              ===================
echo                   1.%carest3%                        2.CALENTAR
echo             ===================              ===================
echo.


echo             ===================              ===================
echo               3.MANTENIMIENTO                      4.COMPRAR
echo             ===================              ===================
echo.


echo             ===================              ===================
echo                 5.TRABAJAR                        6.VOLVER
echo             ===================              ===================
echo.

set /p accion= Que quieres hacer?
if %accion%==1 goto modswitch3
if %accion%==2 goto modcalentar
if %accion%==3 goto modmantenimiento3
if %accion%==4 goto modtienda
if %accion%==5 goto modtrabajar
if %accion%==6 goto modcaldera

goto modacciones3


:modacciones4
cls
set accion=0
echo             ===================              ===================
echo                   1.%carest4%                        2.HELADO
echo             ===================              ===================
echo.


echo             ===================              ===================
echo               3.MANTENIMIENTO                      4.COMPRAR
echo             ===================              ===================
echo.


echo             ===================              ===================
echo                 5.TRABAJAR                        6.VOLVER
echo             ===================              ===================
echo.

set /p accion= Que quieres hacer?
if %accion%==1 goto modswitch4
if %accion%==2 goto modhelado
if %accion%==3 goto modmantenimiento4
if %accion%==4 goto modtienda
if %accion%==5 goto modtrabajar
if %accion%==6 goto modcongel

goto modacciones4


:modmochila
cls
set accion=0
    echo             ===================              ===================
    echo                   OBJETOS                         CANTIDAD
    echo             ===================              ===================
echo.

    echo             ===================              ===================
    echo                   DINERO                            %objdinero%
    echo             ===================              ===================
echo.
if %tost%==1 (
    echo             ===================              ===================
    echo                   TOSTADA                           %objtostada%
    echo             ===================              ===================
)
echo.
if %lavado%==1 (
    echo             ===================              ===================
    echo                   LIMPIADOR                         %objlimpiador%
    echo             ===================              ===================
)
echo.
if %calent%==1 (
    echo             ===================              ===================
    echo                     GAS                             %objgas%
    echo             ===================              ===================
)
echo.
if %congel%==1 (
    echo             ===================              ===================
    echo                   HELADO                            %objhelado%
    echo             ===================              ===================
)
echo.
if %chip%==1 (
    echo             ===================              ===================
    echo               CHIP DE MEJORA                        %chip%
    echo             ===================              ===================
)
echo.
set /p accion= Pulsa ENTER para volver.
if %ultelect%==1 (
  if %tost%==1 (
   goto modtostadora
  )
)
if %ultelect%==2 (
  if %lavado%==1 (
   goto modlavado
  )
)
if %ultelect%==3 (
  if %calent%==1 (
goto modcaldera
  )
)
if %ultelect%==4 (
  if %congel%==1 (
goto modcongel
  )
)
if %ultelect%==5 (
  if %tost%==1 (
goto modmejora
  )
)


:modlimpieza
cls
echo Limpias las tostadora
set carlimp1=6
set /p accion= Pulsa ENTER para volver
goto modgastos


:modmantenimiento2
cls
if %carmanten2% LEQ 0 (
set /a objdinero=objdinero-100
echo El arreglo te cuesta 100
if %objdinero% LEQ 99 (
echo Pides un prestamo de dinero que tienes que devolver.
)
echo Arreglas y limpias la lavadora
set carmanten2=6
set /p accion= Pulsa ENTER para volver
goto modgastos
) else (
echo Limpias la lavadora
set carmanten2=6
set /p accion= Pulsa ENTER para volver
goto modgastos
)


:modmantenimiento3
cls
if %carmanten3% LEQ 0 (
set /a objdinero=objdinero-100
echo El arreglo te cuesta 100
if %objdinero% LEQ 99 (
echo Pides un prestamo de dinero que tienes que devolver.
)
echo Arreglas y limpias la caldera
set carmanten3=6
set /p accion= Pulsa ENTER para volver
goto modgastos
) else (
echo Limpias la caldera
set carmanten3=6
set /p accion= Pulsa ENTER para volver
goto modgastos
)


:modmantenimiento4
cls
if %carmanten4% LEQ 0 (
set /a objdinero=objdinero-100
echo El arreglo te cuesta 100
if %objdinero% LEQ 99 (
echo Pides un prestamo de dinero que tienes que devolver.
)
echo Arreglas y limpias el congelador
set carmanten4=6
set /p accion= Pulsa ENTER para volver
goto modgastos
) else (
echo Limpias el congelador
set carmanten4=6
set /p accion= Pulsa ENTER para volver
goto modgastos
)


:modswitch1
cls

if %carener1%==ON (
    set cargasto1=0
    color 0F
    echo Has apagado la tostadora
    if %cartemp1% GEQ 1 (
    set /a cartemp1=%cartemp1%-1
    )
    set carener1=OFF
    set carest1=ENCENDER
    set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
    set /p accion=Pulsa ENTER para volver
    goto modgastos
) else (
    if %carener1%==OFF (
	set cargasto1=1
	set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
        color F0
        echo Has encendido la tostadora
        set carener1=ON
        set carest1=APAGAR
        set /p accion=Pulsa ENTER para volver
        goto modgastos
    )
)

:modswitch2
cls

if %carener2%==ON (
    set cargasto2=0
    set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
    color 0F
    echo Has apagado la lavadora
    set carener2=OFF
    set carest2=ENCENDER
    set /p accion=Pulsa ENTER para volver
    goto modgastos
) else (
    if %carener2%==OFF (
	set cargasto2=1
	set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
        color F0
        echo Has encendido la lavadora
        set carener2=ON
        set carest2=APAGAR
        set /p accion=Pulsa ENTER para volver
        goto modgastos
    )
)

:modswitch3
cls

if %carener3%==ON (
    set cargasto3=0
    set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
    color 0F
    echo Has apagado la caldera
    set carener3=OFF
    set carest3=ENCENDER
    set /p accion=Pulsa ENTER para volver
    goto modgastos
) else (
    if %carener3%==OFF (
	set cargasto3=1
	set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
        color F0
        echo Has encendido la caldera
        set carener3=ON
        set carest3=APAGAR
        set /p accion=Pulsa ENTER para volver
        goto modgastos
    )
)

:modswitch4
cls

if %carener4%==ON (
    set cargasto4=0
    set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
    color 0F
    echo Has apagado el congelador
    set carener4=OFF
    set carest4=ENCENDER
    set /p accion=Pulsa ENTER para volver
    goto modgastos
) else (
    if %carener4%==OFF (
	set cargasto4=1
	set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
        color F0
        echo Has encendido el congelador
        set carener4=ON
        set carest4=APAGAR
        set /p accion=Pulsa ENTER para volver
        goto modgastos
    )
)

:modtienda
cls
set accion=0
    echo             ===================              ===================
    echo                  1.VOLVER                       DINERO: !objdinero!
    echo             ===================              ===================
echo.
if %chip%==0 (
    echo             ===================              ===================
    echo              2.CHIP DE MEJORA                   PRECIO:  500
    echo             ===================              ===================
echo.
)
if %tost%==1 (
    echo             ===================              ===================
    echo               3.TOSTADAS/5uds                   PRECIO:  100
    echo             ===================              ===================
echo.
)
if %lavado%==1 (
    echo             ===================              ===================
    echo               4.LIMPIADOR/3uds                  PRECIO:  250
    echo             ===================              ===================
echo.
)
if %calent%==1 (
    echo             ===================              ===================
    echo                5.GAS/6uds                       PRECIO:  450
    echo             ===================              ===================
echo.
)
if %congel%==1 (
    echo             ===================              ===================
    echo                6.HELADO/1uds                    PRECIO:  50
    echo             ===================              ===================
echo.
)
if %tost%==0 (
    echo             ===================              ===================
    echo                7.TOSTADORA                      PRECIO:  100
    echo             ===================              ===================
echo.
)
if %mejoracasa% LEQ 3 (
    echo             ===================              ===================
    echo                8.MEJORA CASA                    PRECIO:  !preciomejora!
    echo             ===================              ===================
echo.
)
set /p accion= Que quiere comprar.
if %accion%==1 (
if %ultelect%==1 (
  if %tost%==1 (
   goto modgastos
  )
)
if %ultelect%==2 (
  if %lavado%==1 (
   goto modgastos
  )
)
if %ultelect%==3 (
  if %calent%==1 (
goto modgastos
  )
)
if %ultelect%==4 (
  if %congel%==1 (
goto modgastos
  )
)
)

if %accion%==2 (
    if %chip%==0 (
        if %objdinero% GEQ 500 (
            echo Has comprado un CHIP DE MEJORA
            set chip=1
            set /a objdinero=%objdinero%-500
            pause
            goto modtienda
        ) else (
            echo No tienes dinero suficiente, posees %objdinero%
            pause
            goto modtienda
        )
    ) else (
        echo Ya tienes un CHIP DE MEJORA.
        pause
        goto modtienda
    )
)

if %accion%==3 (
    if %tost%==1 (
        if %objdinero% GEQ 100 (
        set /a objtostada+=5
        set /a objdinero=%objdinero%-100
        echo Has comprado 5 TOSTADAS
        pause
        goto modtienda
     ) else (
        echo No tienes dinero suficiente, posees %objdinero%
        pause
        goto modtienda
     )
     ) else (
	goto modtienda
     )
)

if %accion%==4 (
    if %lavado%==1 (
        if %objdinero% GEQ 250 (
        set /a objlimpiador+=3
        set /a objdinero=%objdinero%-250
        echo Has comprado 3 LIMPIADORES
        pause
        goto modtienda
     ) else (
        echo No tienes dinero suficiente, posees %objdinero%
        pause
        goto modtienda
     )
     ) else (
	goto modtienda
     )
)

if %accion%==5 (
    if %calent%==1 (
        if %objdinero% GEQ 450 (
        set /a objgas+=6
        set /a objdinero=%objdinero%-450
        echo Has comprado 6 BOMBONAS DE GAS
        pause
        goto modtienda
     ) else (
        echo No tienes dinero suficiente, posees %objdinero%
        pause
        goto modtienda
     )
     ) else (
	goto modtienda
     )
)

if %accion%==6 (
    if %congel%==1 (
        if %objdinero% GEQ 50 (
        set /a objhelado+=1
        set /a objdinero=%objdinero%-50
        echo Has comprado 1 HELADO
        pause
        goto modtienda
     ) else (
        echo No tienes dinero suficiente, posees %objdinero%
        pause
        goto modtienda
     )
     ) else (
	goto modtienda
     )
)

if %accion%==7 (
    if %tost%==0 (
        if %objdinero% GEQ 100 (
        set tost=1
        set /a objdinero=%objdinero%-100
        echo Has comprado 1 TOSTADORA
	set carener1=ON
	set carest1=APAGAR
	set cartemp1=3
	set carlimp1=6
	set cargasto1=1
	set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
        pause
        goto modtienda
     ) else (
        echo No tienes dinero suficiente, posees %objdinero%
        pause
        goto modtienda
     )
     ) else (
	goto modtienda
     )
)

if !accion!==8 (
    if !mejoracasa! LEQ 3 (
        if !objdinero! GEQ !preciomejora! (
            set /a objdinero-=!preciomejora!
            set /a mejoracasa+=1
            set /a preciomejora+=250
            echo Has mejorado la casa, has aumentado los fusibles maximos.
            pause
            goto modtienda
        ) else (
            echo No tienes dinero suficiente, posees !objdinero!
            pause
            goto modtienda
        )
    ) else (
        echo Ya alcanzaste el nivel máximo de mejora.
        pause
        goto modtienda
    )
)

goto modtienda


:modcocinar
if %carener1%==ON (
    cls
    set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
    if !sumagasto! GTR !mejoracasa! (
    goto modapagon
    )
    if %objtostada% GEQ 1 (
        if %carlimp1% GEQ 1 (
            color 0F
            timeout /t 1 > nul
            color F0
            echo Has hecho una tostada
            set /a objtostada=%objtostada%-1
	    if %cartemp1% LSS 7 (
	    set /a cartemp1=%cartemp1%+1
	    )
            timeout /t 2 > nul
            cls
            echo Te la comes
	    if %estham%==5 (
		echo No tienes hambre.
		) else (
	    		if %estham% LSS 4 (
	    		set /a estham=%estham%+1
			echo Tienes hambre aun.
	      		) else (
				set /a estham=%estham%+1
				echo Ya no tienes hambre.
		)
	)
            set /a carlimp1=%carlimp1%-1
            set /p accion=Pulsa ENTER para volver
            goto modgastos
        ) else (
            color 0F
            timeout /t 1 > nul
            color F0
            echo Has hecho una tostada
            set /a objtostada=%objtostada%-1
            timeout /t 2 > nul
            cls
            echo Tienes restos negros y huele muy fuerte a quemado
            echo Los ignoras
            echo Te la comes
	    set /a estham=%estham%+1
            echo Ya no tienes hambre
            set /a estsalud=%estsalud%-2
            set /p accion=Pulsa ENTER para volver
            goto modgastos
        )
    ) else (
        echo No hay tostadas
        set /p accion=Pulsa ENTER para volver
        goto modtostadora
    )
) else (
    echo No hay energia
    set /p accion=Pulsa ENTER para volver
    goto modtostadora
)


:modlavar
if %carener2%==ON (
    cls
    set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
    if !sumagasto! GTR !mejoracasa! (
    goto modapagon
    )
    if %objlimpiador% GEQ 1 (
        if %carmanten2% GEQ 1 (
            color 0F
            timeout /t 1 > nul
            color F0
            color 30
            echo Has lavado la ropa
            set /a objlimpiador=%objlimpiador%-1
	    timeout /t 2 > nul
            color F0
	    set estaseo=3
            set /a carmanten2=%carmanten2%-1
            set /p accion=Pulsa ENTER para volver
            goto modgastos
        ) else (
            echo lavadora estropeada no puedes lavar con ella, arreglala
            set /p accion=Pulsa ENTER para volver
            goto modgastos
        )
    ) else (
        echo No hay limpiador
        set /p accion=Pulsa ENTER para volver
        goto modlavado
    )
) else (
    echo No hay energia
    set /p accion=Pulsa ENTER para volver
    goto modlavado
)

:modcalentar
if %carener3%==ON (
    cls
    set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!
    if !sumagasto! GTR !mejoracasa! (
    goto modapagon
    )
    if %objgas% GEQ 1 (
        if %carmanten3% GEQ 1 (
            color 0F
            timeout /t 1 > nul
            color F0
	    timeout /t 1 > nul
	    color CF
            echo Te das un bano caliente
            set /a objgas=%objgas%-1
	    timeout /t 2 > nul
	    color F0
	    if %estdelay%==0 (
	    set /a estaccio=!estaccio!+3
	    ) else (
            cls
	    echo Tus cuerpo no se puede relajar mas hoy.
	    )
	    set estdelay=1
            set /a carmanten3=%carmanten3%-1
            set /p accion=Pulsa ENTER para volver
            goto modgastos
        ) else (
            echo caldera estropeada no tienes agua caliente, arreglala
            set /p accion=Pulsa ENTER para volver
            goto modgastos
        )
    ) else (
        echo No hay gas
        set /p accion=Pulsa ENTER para volver
        goto modcaldera
    )
) else (
    echo No hay energia
    set /p accion=Pulsa ENTER para volver
    goto modcaldera
)

:modhelado
    cls
    if %objhelado% GEQ 1 (
            color BF
            echo Sacas un fresco helado del congelador
            set /a objhelado=%objhelado%-1
            timeout /t 2 > nul
            cls
            echo Te tomas un delicioso helado
            timeout /t 1 > nul
            color F0
	    if %estsalud%==5 (
		echo Te refresca y estas perfecto fisicamente.
	    	set /a estsalud=%estsalud%+2
		) else (
	    		if %estsalud% LSS 4 (
	    		set /a estsalud=%estsalud%+2
			echo Te refresca ya casi no te duele la pesadez del cuerpo.
	      		) else (
				set /a estsalud=%estsalud%+1
				echo Te refresca pero aun te duele el cuerpo.
		)
	)
            set /p accion=Pulsa ENTER para volver
            goto modgastos
    ) else (
        echo No hay helados
        set /p accion=Pulsa ENTER para volver
        goto modcongel
)

:modtrabajar
cls
echo Has trabajado
set /a recib=%estaseo%*50
echo Ganas: %recib%
set /a objdinero=%objdinero%+%recib%
set /p accion= Pulsa ENTER para volver
goto modgastos




:modmejora
cls
set accion=0
       echo             ===================
       echo                  1.VOLVER     
       echo             ===================
echo.
if %chip%==1 (
    if %carlimp1% GEQ 5 (
        if %lavado%==0 (
        echo             ===================
        echo               LAVADORA     2
        echo             ===================
        )
    )
)
echo.
if %chip%==1 (
    if %cartemp1% GEQ 5 (
        if %calent%==0 (
        echo             ===================
        echo               CALDERA      3
        echo             ===================
        )
    )
)
echo.
if %chip%==1 (
    if %cartemp1% LEQ 1 (
        if %congel%==0 (
        echo             ===================
        echo               CONGELADOR    4
        echo             ===================
        )
    )
)
echo.
set /p accion= A que quieres mejorar.
if %accion%==1 (
goto modelector
)
if %accion%==2 (
    if %chip%==1 (
        if %carlimp1% GEQ 5 (
            if %lavado%==0 (
            set lavado=1
            set chip=0
            set tost=0
	    set carener2=ON
	    set carest2=APAGAR
	    set carlav2=3
	    set carmanten2=6
	    set cargasto2=1
	    set cargasto1=0
            goto modelector
        ) else (
            echo Mejora no valida
            pause
            goto modelector
           )
        )
    )
)
if %accion%==3 (
    if %chip%==1 (
        if %cartemp1% GEQ 5 (
            if %calent%==0 (
            set calent=1
            set chip=0
            set tost=0
	    set carener3=ON
	    set carest3=APAGAR
	    set cartemp3=3
	    set carmanten3=6
	    set cargasto3=1
	    set cargasto1=0
            goto modelector
        ) else (
            echo Mejora no valida
            pause
            goto modelector
           )
        )
    )
)
if %accion%==4 (
    if %chip%==1 (
        if %cartemp1% LEQ 1 (
            if %congel%==0 (
            set congel=1
            set chip=0
            set tost=0
	    set carener4=ON
	    set carest4=APAGAR
	    set cartemp4=6
	    set carmanten4=6
	    set cargasto4=1
	    set cargasto1=0
            goto modelector
        ) else (
            echo Mejora no valida
            pause
            goto modelector
           )
        )
    )
)

goto modmejora


:modapagon
cls
color 0F

set cargasto1=0
set cargasto2=0
set cargasto3=0
set cargasto4=0
set carest1=ENCENDER
set carener1=OFF
set carest2=ENCENDER
set carener2=OFF
set carest3=ENCENDER
set carener3=OFF
set carest4=ENCENDER
set carener4=OFF
set /a sumagasto=!cargasto1!+!cargasto2!+!cargasto3!+!cargasto4!

echo Has  sobrecargado la red de la casa.
echo Han saltado los fusibles, se ha ido la luz.
echo Los electrodomesticos se han apagado.

set /p accion=Pulsa ENTER para volver
goto modelector

:modfinal
cls

echo FELICIDADES, HAS COMPLETADO MI JUEGO!
echo.
echo ESPERO QUE TE HUBIESE GUSTADO,
echo ES MI PRIMER PROYECTO DE
echo DESARROLLO DE APLICACIONES WEB
echo.
echo PROYECTO DESARROLLADO POR:
echo Javier Martinez Panadero
echo.
set /p accion=Pulsa para volver al inicio
goto moddatos