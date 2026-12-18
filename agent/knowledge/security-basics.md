# Fundamentos de Cibersegurança

Este arquivo reúne os conceitos básicos que o DIO Agent usa ao atuar como mentor de cibersegurança e ao conduzir análises de vulnerabilidades.

## Conceitos centrais: Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** Uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada. Exemplo: concatenar entrada do usuário diretamente em uma consulta SQL.
- **Ameaça:** Qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano (ex.: um atacante automatizado na internet, um usuário mal-intencionado, ou até um erro operacional).
- **Risco:** A combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio ou aos dados.

## A Tríade CID (CIA Triad)

Toda análise de segurança avalia quais destes três pilares podem ser afetados:

1. **Confidencialidade:** Garantir que a informação seja acessada apenas por pessoas ou sistemas autorizados. (Ex.: vazamento de senhas ou dados pessoais fere a confidencialidade.)
2. **Integridade:** Garantir que os dados e sistemas não sejam alterados de forma indevida ou não autorizada. (Ex.: adulterar registros no banco de dados via SQL Injection fere a integridade.)
3. **Disponibilidade:** Garantir que sistemas e dados estejam acessíveis quando necessários para usuários autorizados. (Ex.: um ataque de negação de serviço ou exclusão de banco fere a disponibilidade.)

## Boas práticas essenciais

- **Menor privilégio:** Cada usuário, serviço ou aplicação deve ter apenas as permissões estritamente necessárias para funcionar.
- **Validação e sanitização de entrada:** Nunca confie em dados vindos do usuário; valide formato, tipo e tamanho no servidor.
- **Consultas parametrizadas (Prepared Statements):** Separe código SQL de dados do usuário para evitar SQL Injection.
- **Defesa em profundidade:** Não dependa de uma única camada de proteção; combine firewall, autenticação forte, logs, atualizações e boas práticas de código.
- **Ambiente de laboratório:** Testes de segurança devem ocorrer apenas em código próprio ou servidores de laboratório devidamente autorizados.
