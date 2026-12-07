# Recomeço Gestor FIFO — MVP

Sistema web mobile-first desenvolvido para a Associação Beneficente e Comunitária Recomeço (Osasco/SP), com foco na redução do desperdício de alimentos perecíveis (regra FIFO) e na organização da distribuição assistencial por janelas horárias (ODS 2 — Meta 2.1).

## Escopo Funcional (MVP)
- RF01: Cadastro rápido de lotes recebidos com validação de data futura e botões de incremento.
- RF02: Painel de estoque ordenado automaticamente por vencimento (FIFO) com níveis de prioridade (URGENTE, ATENCAO, REGULAR).
- RF03: Filtro de famílias agendadas por janela horária (09h-10h, 10h-11h, 11h-12h).
- RF04: Baixa atômica de estoque com bloqueio de retirada duplicada no mesmo ciclo mensal.
- RF05: Resumo operacional e exportação restrita ao perfil coordenação.

## Requisitos Não Funcionais & Engenharia
- RNF01 / RNF02: Controle de acesso por perfil (voluntario / coordenador) e minimização de dados (LGPD — mascaramento parcial de CPF).
- RNF03: Arquitetura leve sem imagens pesadas para carregamento rápido em rede móvel 4G.
- RNF04: Acessibilidade WCAG AA (contraste >= 4,5:1, tipografia >= 16px, alvos de toque >= 48px e sinalização multimodal).

## Como Executar Localmente e Testar
    pip install -r requirements.txt
    python -m pytest -v --cov=app
    python run.py
