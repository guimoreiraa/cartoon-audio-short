# cartoon-audio-short

Skill do Claude Code que faz vídeos verticais em cartoon: ideias, roteiro e MP4 final a partir da locução.

## Instalar em outro PC

Como o repositório é privado, entre antes na conta do GitHub:

```
gh auth login
gh auth setup-git
```

Depois, no terminal:

```
claude plugin marketplace add guimoreiraa/cartoon-audio-short
claude plugin install cartoon-audio-short@guimoreiraa-skills
```

Abra uma sessão nova e use `/cartoon-audio-short:cartoon-audio-short`.

## Requisitos

- Node 22.6+, Python 3, ffmpeg, git (no Windows, Git Bash)
- `pip install numpy pillow`
- `npm i -g playwright` e `npx playwright install chromium`

## Atualizar

```
claude plugin marketplace update guimoreiraa-skills
claude plugin update cartoon-audio-short@guimoreiraa-skills
```

## Pendência conhecida

O `SKILL.md` cita `mix.py`, que não veio no kit original. O `audio.py` de exemplo faz a mixagem sozinho e gera `mix_raw.wav`.

## Créditos

`kit/vendor/toon.ts` vem de [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) (MIT).
