<p align="center">
  <img src="res/logo.svg" width="120" alt="JVDesk">
</p>

<h1 align="center">JVDesk</h1>

<p align="center">
  Ferramenta de acesso remoto da <a href="https://jvtech.dev.br">JV Tech</a> para suporte técnico aos clientes.
</p>

## O que é

O **JVDesk** é o cliente de acesso remoto usado pela JV Tech nos atendimentos de
suporte. O cliente abre o programa, informa o **ID** e a **senha** exibidos na
tela, e o técnico acessa a máquina para resolver o problema — sem precisar
instalar nem configurar nada.

Download para clientes: **https://jvtech.dev.br/acesso-remoto**

## Origem e licença

Este projeto é um **fork do [RustDesk](https://github.com/rustdesk/rustdesk)**,
software de código aberto distribuído sob a licença **AGPL-3.0**. Todos os
créditos pelo desenvolvimento original são da equipe do RustDesk
(Purslane Tech Pte. Ltd. e contribuidores).

As alterações deste fork são apenas de identidade visual (nome JVDesk, cores e
logo da JV Tech) e de configuração padrão: o cliente já vem apontando para o
servidor próprio da JV Tech/GIPAY, e o usuário pode trocar o servidor nas
configurações a qualquer momento. O código modificado permanece aberto sob a
mesma licença AGPL-3.0 — veja o arquivo [LICENSE](LICENSE).

O JVDesk é usado internamente pela JV Tech como ferramenta de suporte; não é
um produto vendido nem é afiliado ao RustDesk.

## Identidade visual

- Verde primário: `#2FD6A5`
- Azul-marinho: `#0B1B2B`
- Branco: `#FFFFFF`
- Logo: monograma JV da JV Tech (`res/logo.svg`)

## Compilação

As instruções de build são as mesmas do projeto original — consulte a
[documentação do RustDesk](https://rustdesk.com/docs/en/dev/build/) e os
workflows em `.github/workflows/`.
