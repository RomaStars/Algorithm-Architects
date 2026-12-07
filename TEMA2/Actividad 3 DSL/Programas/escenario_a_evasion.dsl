// Escenario A: Patrulla con evasion de obstaculos y control critico de bateria
mision patrulla_segura {
    umbral_obstaculo = 3.5;
    bateria_critica = 18.0;
    mision_activa = verdadero;
    retorno_activado = falso;

    armar_motores();
    despegar(10.0);
    registrar_evento("Patrulla iniciada a 10m");

    mientras mision_activa && !retorno_activado hacer
        bateria_actual = leer_bateria();
        dist_obs = distancia_obstaculo();

        si bateria_actual < bateria_critica entonces
            registrar_evento("ALERTA: Bateria critica, abortando patrulla y activando RTL");
            activar_retorno_base();
            retorno_activado = verdadero;
            mision_activa = falso;
        sino_si dist_obs < umbral_obstaculo entonces
            registrar_evento("Obstaculo cercano detectado; maniobra de evasion");
            ascender_relativo(3.0);
            mover_a(15.0, 10.0, 13.0);
        sino
            mover_a(20.0, 15.0, 10.0);
        fin_si;
    fin_mientras;

    si !retorno_activado entonces
        aterrizar_seguro();
        desarmar_motores();
    fin_si;
}