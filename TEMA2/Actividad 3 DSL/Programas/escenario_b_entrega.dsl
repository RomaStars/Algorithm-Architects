// Escenario B: Mision de entrega con pre-chequeo, aproximacion y plan alternativo
mision entrega_paquete {
    destino_x = 120.0;
    destino_y = 85.0;
    altitud_objetivo = 25.0;
    bateria_minima_despegue = 35.0;
    margen_seguridad_bat = 20.0;
    umbral_prox = 4.0;

    bat_inicial = leer_bateria();
    obs_inicial = distancia_obstaculo();
    estabilidad_ok = lectura_estable();

    si bat_inicial >= bateria_minima_despegue && obs_inicial > umbral_prox && estabilidad_ok entonces
        armar_motores();
        despegar(altitud_objetivo);
        mover_a(destino_x, destino_y, altitud_objetivo);

        bat_en_ruta = leer_bateria();
        obs_en_ruta = distancia_obstaculo();
        estabilidad_ruta = lectura_estable();

        si bat_en_ruta >= margen_seguridad_bat && obs_en_ruta > umbral_prox && estabilidad_ruta entonces
            liberar_carga();
            activar_baliza();
            registrar_evento("Carga entregada; avanzando a siguiente punto");
            mover_a(140.0, 100.0, altitud_objetivo);
            aterrizar_seguro();
            desarmar_motores();
        sino
            registrar_evento("Condicion adversa en ruta: ejecutando plan alternativo RTL");
            activar_retorno_base();
            aterrizar_seguro();
            desarmar_motores();
        fin_si;
    sino
        registrar_evento("Condiciones iniciales inseguras: mision cancelada sin armar motores");
    fin_si;
}