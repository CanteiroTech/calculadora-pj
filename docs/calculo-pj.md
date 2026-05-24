# Cálculo PJ - Regras de Negócio

Este documento descreve a finalidade de cada atributo retornado pelo endpoint de cálculo de prestação de serviços como Pessoa Jurídica (PJ), detalhando a lógica matemática e contábil utilizada para a composição dos valores.

## Atributos Principais

### valor_bruto

- **Descrição:** O faturamento total bruto da empresa no mês corrente, equivalente ao valor total das notas fiscais emitidas.
- **Regra de Negócio:** Reflete diretamente o valor de entrada (`valor_bruto`) fornecido na requisição. É convertido internamente de ponto flutuante para o tipo decimal exato baseado em string para evitar imprecisões de arredondamento binário.

### valor_liquido

- **Descrição:** O saldo financeiro real que sobra para a empresa após a dedução de todos os impostos federais, encargos previdenciários e custos operacionais fixos.
- **Regra de Negócio:** Calculado subtraindo o total de descontos do faturamento bruto.
- _Fórmula:_ `valor_liquido = valor_bruto - descontos.total_descontos`

### valor_liquido_disponivel

- **Descrição:** O montante financeiro líquido que o profissional pode, de fato, utilizar para consumo no mês atual sem comprometer as obrigações futuras de médio e longo prazo (férias, décimo terceiro e provisão de segurança).
- **Regra de Negócio:** Calculado subtraindo o somatório das provisões do valor líquido total.
- _Fórmula:_ `valor_liquido_disponivel = valor_liquido - provisoes.total_provisoes`

### pro_labore_bruto

- **Descrição:** O salário oficial do sócio-administrador sobre o qual incidirão os impostos de Pessoa Física (INSS e IRRF).
- **Regra de Negócio:** \* Para profissionais de TI e Engenharia: Definido estritamente como 28% do `valor_bruto` para cumprir a exigência legal do Fator R, permitindo o enquadramento no Anexo III do Simples Nacional.
- Para demais profissionais (como Designers): Fixado no valor do salário mínimo vigente (R$ 1.621,00), que é o piso legal permitido pela Receita Federal.

### pro_labore_liquido

- **Descrição:** O valor líquido que o sócio recebe em sua conta de Pessoa Física a título de salário, após a retenção dos impostos na fonte.
- **Regra de Negócio:** Subtrai-se do pró-labore bruto os valores correspondentes ao INSS e ao IRRF da Pessoa Física.
- _Fórmula:_ `pro_labore_liquido = pro_labore_bruto - descontos.inss - descontos.irrf`

### lucro_total

- **Descrição:** O lucro líquido total gerado pela atividade empresarial que está disponível para distribuição isenta de impostos, antes da retenção de reservas.
- **Regra de Negócio:** Obtido através da diferença entre o valor líquido total e o pró-labore líquido do sócio.
- _Fórmula:_ `lucro_total = valor_liquido - pro_labore_liquido`

### distribuicao_lucros

- **Descrição:** A parcela do lucro que pode ser transferida imediatamente para a conta de Pessoa Física do sócio para gastos correntes, respeitando a retenção das provisões recomendadas.
- **Regra de Negócio:** Calculado subtraindo o pró-labore líquido do valor líquido disponível, garantindo que as provisões fiquem retidas no caixa da empresa.
- _Fórmula:_ `distribuicao_lucros = valor_liquido_disponivel - pro_labore_liquido`

---

## Bloco: descontos

### das

- **Descrição:** Documento de Arrecadação do Simples Nacional. Imposto unificado pago pela Pessoa Jurídica.
- **Regra de Negócio:** Baseado na alíquota inicial do Anexo III do Simples Nacional, correspondente a 6% sobre o faturamento bruto mensal.
- _Fórmula:_ `das = valor_bruto * 0.06`

### inss

- **Descrição:** Contribuição previdenciária recolhida sobre o salário do sócio (pró-labore).
- **Regra de Negócio:** Aplica-se a alíquota de 11% sobre o valor do `pro_labore_bruto`. O cálculo possui uma trava de segurança baseada no Teto da Previdência Social (R$ 8.475,55). Se o pró-labore ultrapassar o teto, o desconto é fixado no valor máximo permitido.
- _Fórmula:_ `inss = min(pro_labore_bruto * 0.11, TETO_INSS * 0.11)`

### irrf

- **Descrição:** Imposto de Renda Retido na Fonte sobre o pró-labore do sócio.
- **Regra de Negócio:** Aplica-se a tabela progressiva oficial da Receita Federal sobre a base de cálculo, que é o pró-labore deduzido do INSS pago.
- _Base de Cálculo:_ `base_irrf = pro_labore_bruto - inss`
- _Faixas de Alíquota:_ Isento até R$ 2.259,20; 7,5% até R$ 2.826,65; 15% até R$ 3.751,05; 22,5% até R$ 4.664,68; e 27,5% para valores superiores, aplicando-se as respectivas parcelas de dedução fixadas por lei.

### contabilidade

- **Descrição:** Custo fixo relativo aos honorários do escritório de contabilidade para manutenção legal do CNPJ.
- **Regra de Negócio:** Valor fixado estritamente como uma constante de R$ 150,00 no sistema.

### total_descontos

- **Descrição:** O somatório de todos os impostos e custos operacionais deduzidos do faturamento da empresa.
- **Regra de Negócio:** Soma simples dos valores previamente quantizados e arredondados de DAS, INSS, IRRF e contabilidade.

---

## Bloco: provisoes

Os cálculos deste bloco utilizam o método de arredondamento individual prévio para evitar discrepâncias de centavos na soma final.

### decimo_terceiro

- **Descrição:** Provisão mensal necessária para garantir um salário extra (13º) ao final de 12 meses de prestação de serviços.
- **Regra de Negócio:** Divisão do valor líquido mensal por 12.
- _Fórmula:_ `decimo_terceiro = valor_liquido / 12`

### ferias

- **Descrição:** Provisão mensal para garantir 30 dias de descanso remunerado acrescido do terço constitucional.
- **Regra de Negócio:** Calcula-se o equivalente a um mês de receita líquida acrescido de um terço, dividindo o total por 12 meses.
- _Fórmula:_ `ferias = (valor_liquido + (valor_liquido / 3)) / 12`

### reserva_emergencia

- **Descrição:** Provisão mensal destinada à criação de um fundo de segurança para cobrir períodos de vacância ou rescisão contratual abrupta.
- **Regra de Negócio:** Retenção fixa de 10% do valor líquido mensal da empresa.
- _Fórmula:_ `reserva_emergencia = valor_liquido * 0.10`

### total_provisoes

- **Descrição:** O total de capital que deve ser retido e poupado no mês corrente.
- **Regra de Negócio:** Soma das variáveis `decimo_terceiro`, `ferias` e `reserva_emergencia` após terem sido devidamente arredondadas.

---

## Bloco: parametros

### regime

- **Descrição:** Identificação textual do regime tributário aplicado ao cálculo.
- **Regra de Negócio:** Retorna "Simples Nacional - Anexo III (Fator R)" caso a flag de TI/Engenharia seja verdadeira, ou apenas "Simples Nacional - Anexo III" para as demais profissões liberais.

### das

- **Descrição:** Exibição textual da alíquota base utilizada no cálculo da empresa.
- **Regra de Negócio:** Converte a alíquota decimal em formato de porcentagem inteira para exibição em tela.
