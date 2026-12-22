-- Complemento del DBML para revisión. Requiere que existan las tablas del esquema acr.
CREATE UNIQUE INDEX UQ_ms_causas_raiz_causa_nodo_id
    ON acr.ms_causas_raiz (causa_nodo_id)
    WHERE causa_nodo_id IS NOT NULL;

CREATE UNIQUE INDEX UQ_h_reprogramaciones_accion_id_pendiente
    ON acr.h_reprogramaciones (accion_id)
    WHERE estado_reprogramacion_id = 1;
