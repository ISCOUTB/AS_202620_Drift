# Cierre de DRIFT (S17): aplicación de la retroalimentación

Guía del cierre arquitectónico: qué se recibió, qué se cambió, dónde está cada evidencia y cómo comprobarla. También sirve como guía final del proyecto (revisión S16, C1: «no se identificó guía final separada»).

## Los ocho elementos de la entrega

| # | Elemento | Dónde está |
|---|---|---|
| 1 | Matriz de retroalimentación, con el origen de cada recomendación | [Matriz](matriz-retroalimentacion.md), §1 y §3. El jurado no entregó formulario y no hubo revisión entre pares: se declara así, con 0 recomendaciones atribuidas a cada uno |
| 2 | Clasificación: aceptada, rechazada o aplazada | [Matriz](matriz-retroalimentacion.md), §2 y §3: 23 aceptadas, 3 rechazadas y 2 aplazadas, de 28 |
| 3 | Motivo técnico de cada rechazo y aplazamiento | [Matriz](matriz-retroalimentacion.md), filas R09, R13, R17, R20, R23 y R28, cada una con su condición para revisarlo |
| 4 | Código y pruebas, con enlace al commit o PR | [PR #73](https://github.com/ISCOUTB/AS_202620_Drift/pull/73), con un commit por cambio aceptado, enlazado en la matriz. 10 archivos de prueba tocados: 2 nuevos y 8 modificados |
| 5 | ADR nuevos o reemplazados, enlazados desde la matriz | [ADR-0026](../adr/0026-cliente-http-compartido-para-las-fuentes.md) y [ADR-0027](../adr/0027-catalogo-local-sin-precios.md), nuevos. [ADR-0008](../adr/0008-persistencia-ejecucion-y-degradacion-de-fuentes.md) marcado como modificado por ADR-0014 y ADR-0027 |
| 6 | Diagramas y arc42 coherentes con el código | [C4 L3](../c4/componentes.md); arc42 [§6.8](../arc42/arc42_6_Vista_Ejecucion.md), [§8.18](../arc42/arc42_8_conceptos_transversales.md), [§9](../arc42/arc42_9_Decisiones_Arquitectonicas.md) y [§11.10 y §11.13](../arc42/arc42-11-riesgos-y-deuda-tecnica.md); [aspectos](../aspectos.md); [contrato 1.10.0](../api/drift/contrato_API_DRIFT.md); [privacidad](../seguridad/privacidad.md) |
| 7 | Pipeline en verde después de los cambios | [§ Estado del pipeline](#estado-del-pipeline) |
| 8 | Retrospectiva con al menos una lección por integrante | [Retrospectiva](retrospectiva.md): 4 lecciones para 4 integrantes, cada una con sus commits |

## Qué cambió en el cierre

| Cambio | Por qué (fila de la matriz) | Evidencia |
|---|---|---|
| Cliente HTTP compartido para las fuentes | Causa probable de E1 a 9,05 s en el despliegue (R01) | ADR-0026, `test_s17_cliente_http_compartido.py`, [evidencia S17](../evidencias/s17-e1-y-laboratorio.md) |
| Sin precios inventados si Steam y su copia faltan | Pregunta 2 de la sustentación; defecto real encontrado al probarla (R02) | ADR-0027, `test_s17_tienda_y_base_caidas.py` |
| `account_deleted` con el id interno, y ensayo de restauración | Pregunta 3: una restauración no debe revivir una cuenta borrada (R03, R05) | Evidencia S17, pasos 4 y 5; arc42 §8.18 |
| Contrato con token y sin límite de tasa; compatibilidad acepta ids de otras tiendas | La lógica no se probaba: casi todo era 401 y 429 (R19) | `ci.yml`, `schemathesis.toml`, contrato 1.10.0 |
| Limitador que olvida las IP y uvicorn sin registro de acceso | Privacidad declaraba algo que el código no hacía (R20, R21) | `test_s13_seguridad_api.py`, privacidad P2 |
| Los 31 hallazgos abiertos de SonarCloud corregidos | Inventario pedido en el corte final (R10) | Matriz §4 |
| Umbrales de F1 a F5 y cifras históricas rotuladas | Revisión S16, C4 (R06, R07, R08) | [Aspectos](../aspectos.md) |
| Auditoría del historial de ADR | Integridad de los ADR aceptados no certificada (R11) | `scripts/auditar_adr.py`: 1 edición encontrada, declarada |

## Alcance entregado frente al comprometido

La comparación punto por punto con la ficha del problema está en el [README del proyecto](../../README.md#estado-frente-a-la-ficha-del-problema). En resumen:

- **Cumplido:** comparar precios y descuentos entre plataformas, filtrar por plataforma, registrar dispositivos y recomendar la opción más conveniente.
- **Parcial:** el historial de precios cubre solo PC y necesita la llave de IsThereAnyDeal, y la estimación de rendimiento da niveles, no FPS.
- **No cumple todavía:** E1 en el despliegue, mientras no se vuelva a medir con ADR-0026.

## Cómo comprobarlo

```powershell
cd backend; python -m pytest tests -q --ignore=tests/test_contract.py
```

```powershell
python scripts/validar_docs.py
```

```powershell
python scripts/auditar_adr.py .
```

En el laboratorio, los pasos de la [evidencia S17](../evidencias/s17-e1-y-laboratorio.md).

## Estado del pipeline

| Commit | Qué contiene | Run del CI | Resultado |
|---|---|---|---|
| `6220c86` (corte final, antes del cierre) | Base revisada | [45296721038](https://github.com/ISCOUTB/AS_202620_Drift/actions/runs/45296721038) | Verde |
| PR #73 (cambios del cierre, `1088018`) | Código, pruebas y documentación | [46322571091](https://github.com/ISCOUTB/AS_202620_Drift/actions/runs/46322571091) | Verde |
| `8a8e44f` en `master` | Fusión del PR #73 | [46330375012](https://github.com/ISCOUTB/AS_202620_Drift/actions/runs/46330375012) | Verde |
| Último commit de `master` (`1a29867`) | Fusión del PR #75: resultados del laboratorio | [46336163503](https://github.com/ISCOUTB/AS_202620_Drift/actions/runs/46336163503) | Verde |

Un commit no puede citar el run de sí mismo, porque el run existe solo después de subirlo. El enlace al run del último commit de `master`, posterior a todos los cambios, va en la entrega de SAVIO, y esta tabla se completa en un commit final de solo documentación.
