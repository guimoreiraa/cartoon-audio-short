# cartoon-audio-short

Skill do Claude Code que faz vídeos verticais em cartoon: dá ideias, escreve o roteiro e transforma a sua locução num MP4 pronto, com música e efeitos.

## Instalar

Cole isto no Claude Code:

> Instale a skill deste repositório e deixe tudo funcionando, seguindo o README: https://github.com/guimoreiraa/cartoon-audio-short

## Passos da instalação (para o Claude)

No Windows, rode os comandos no Git Bash.

1. Veja o que já existe: git, Node 22.6+, Python 3, ffmpeg. Mostre à pessoa o que falta e instale depois do ok dela.
   - Windows: `winget install -e --id Git.Git`, `OpenJS.NodeJS.LTS`, `Python.Python.3.13`, `Gyan.FFmpeg`
   - Mac: `brew install git node python ffmpeg`
   - Se um programa recém-instalado não for encontrado, peça para a pessoa fechar e abrir o Claude Code e continue daqui.
2. Instale as bibliotecas do Python: `python -m pip install numpy pillow` (no Mac, `python3`). Se o Python recusar por ser gerenciado pelo sistema, use um ambiente virtual.
3. Baixe o repositório e copie a skill. Se já existir `~/.claude/skills/cartoon-audio-short`, confira com a pessoa antes de substituir.

   ```bash
   git clone https://github.com/guimoreiraa/cartoon-audio-short.git ~/cartoon-audio-short
   mkdir -p ~/.claude/skills
   cp -r ~/cartoon-audio-short/plugins/cartoon-audio-short/skills/cartoon-audio-short ~/.claude/skills/
   ```

4. Teste tudo. O comando baixa o navegador de renderização se faltar, gera um vídeo de 1 segundo e tem que terminar em `ALL OK`:

   ```bash
   bash ~/.claude/skills/cartoon-audio-short/kit/tools/check.sh
   ```

5. Diga à pessoa para abrir uma sessão nova e digitar `/cartoon-audio-short`.

## Usar

A locução você grava ou gera fora (no ElevenLabs, por exemplo) e envia no chat. O resto a skill faz.

## Alternativa: instalar como plugin

```
claude plugin marketplace add guimoreiraa/cartoon-audio-short
claude plugin install cartoon-audio-short@guimoreiraa-skills
```

Nesse caso o comando é `/cartoon-audio-short:cartoon-audio-short`. Use só uma das duas formas.

## Créditos

- `kit/vendor/toon.ts`: [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) (MIT)
- `kit/vendor/three.module.js`: [three.js](https://github.com/mrdoob/three.js) r160 (MIT)
