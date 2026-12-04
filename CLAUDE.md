# Landing Page Sizebay × Nuvemshop

Leia `DESIGN-GUIDELINES.md` antes de qualquer trabalho. Ele contém a identidade visual (Figma) e as
**regras fixas para blocos HTML no RD Station** (alinhamento, margem no mobile, hovers sem corte,
gradientes animados, convivência com o RD). Aplique-as sempre, sem o usuário precisar pedir.

- Responder em português do Brasil.
- Altura de linha sempre em %.
- Cada bloco: `.css` do fundo (seção) + `.html` só com conteúdo e animações; adicionar ao `build-preview.py`.
- Toda alteração em HTML/CSS: conferir desktop e mobile, commitar, enviar os arquivos ao usuário.
- CSS sempre junto num arquivo só (`rd-css-completo.css`); HTML separado, um por bloco. Nunca enviar HTML e CSS juntos no mesmo arquivo; enviar só o que mudou.
- Animação de entrada só dispara quando o bloco aparece na tela (ver DESIGN-GUIDELINES.md).
