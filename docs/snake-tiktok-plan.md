# 🐍 Snake Bot TikTok Live — Plan del Proyecto

## Resumen
Bot autónomo que juega Snake en un servidor Ubuntu, transmite en vivo a TikTok y permite a los espectadores interactuar mediante regalos para afectar el juego en tiempo real.

---

## Stack Tecnológico

| Componente | Tecnología |
|---|---|
| Juego | Python + pygame |
| Bot IA | Pathfinding (A*) con errores intencionales |
| Eventos TikTok | TikTokLive (Python) |
| Display virtual | Xvfb |
| Streaming | ffmpeg → RTMP TikTok |
| Infraestructura | Docker + Docker Compose |
| Servidor | Hetzner Ubuntu 22.04 (~$4/mes) |

---

## Arquitectura

```
┌─────────────────────────────────────┐
│          Docker Container           │
│                                     │
│  Xvfb (display virtual :99)         │
│       ↑                             │
│  pygame (dibuja el juego)           │
│       ↑                             │
│  Snake Bot (A* pathfinding)  ←──┐  │
│                                  │  │
│  TikTokLive (escucha regalos) ───┘  │
│       ↓                             │
│  ffmpeg (captura :99 → RTMP)        │
└──────────────────┬──────────────────┘
                   ↓
            TikTok Live 🎮
```

---

## Fases del Proyecto

### Fase 1 — El Juego Base
- [ ] Tablero Snake con pygame
- [ ] Lógica básica del juego (movimiento, colisiones, puntuación)
- [ ] Pantalla de game over + reinicio automático
- [ ] HUD: puntuación, velocidad actual, último regalo

### Fase 2 — El Bot IA
- [ ] Algoritmo A* para encontrar la comida
- [ ] Sistema de "errores intencionales" para hacerlo entretenido
- [ ] Niveles de dificultad ajustables en tiempo real
- [ ] El bot nunca se queda quieto

### Fase 3 — Integración TikTok
- [ ] Conectar TikTokLive con la cuenta del streamer
- [ ] Mapear regalos a eventos del juego
- [ ] Mostrar nombre y avatar del usuario en pantalla
- [ ] Tabla de contribuidores en vivo

### Fase 4 — Docker + Servidor
- [ ] Dockerfile con todas las dependencias
- [ ] docker-compose.yml con variables de entorno
- [ ] Script `start.sh` que levanta Xvfb + juego + ffmpeg
- [ ] `restart: always` para recuperación automática
- [ ] Deploy en Hetzner

---

## Mapa de Regalos → Eventos

| Regalo | Valor | Efecto en el juego |
|---|---|---|
| Rose 🌹 | Bajo | +1 manzanita extra |
| TikTok Universe 🌌 | Alto | Turbo speed por 5 seg |
| Lion 🦁 | Medio | Obstáculo aparece |
| Drama Queen 👑 | Medio | Paredes se achican |
| GG 🎮 | Bajo | +100 puntos bonus |
| Cualquier regalo | — | Muestra nombre + avatar del donante |

---

## Estructura de Archivos

```
snake-tiktok/
├── Dockerfile
├── docker-compose.yml
├── start.sh
├── requirements.txt
└── src/
    ├── main.py          # Entry point
    ├── game/
    │   ├── snake.py     # Lógica del juego
    │   ├── board.py     # Tablero y renderizado
    │   └── hud.py       # Interfaz en pantalla
    ├── bot/
    │   └── pathfinder.py  # A* + errores intencionales
    └── tiktok/
        └── events.py    # Listener de regalos
```

---

## Variables de Entorno

```env
TIKTOK_USER=@tu_usuario
STREAM_KEY=tu_stream_key_aqui
DISPLAY_WIDTH=1280
DISPLAY_HEIGHT=720
BOT_ERROR_RATE=0.15      # 15% de chance de "equivocarse"
```

---

## Requisitos Previos

- Cuenta TikTok con **+1000 seguidores**
- Stream Key de TikTok Live Studio
- Servidor con mínimo: 1 vCPU, 1GB RAM, buena subida

---

## Orden de Desarrollo Sugerido

1. Hacer andar el juego solo en local
2. Agregar el bot A*
3. Conectar eventos de TikTok (en local primero)
4. Dockerizar todo
5. Deploy al servidor
6. Probar stream con ffmpeg

---

## Costo Estimado

| Item | Costo |
|---|---|
| Servidor Hetzner CX11 | ~$4/mes |
| Dominio (opcional) | ~$1/mes |
| **Total** | **~$4-5/mes** |
