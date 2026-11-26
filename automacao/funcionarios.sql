-- Base de funcionários do Gestão de Advertências.
-- Troque tabelas, campos e filtros pelos do sistema da empresa.
-- Os nomes depois do AS precisam ser exatamente estes seis.

SELECT
    [CAMPO_CHAPA]    AS CHAPA,
    [CAMPO_EMPRESA]  AS EMPRESA,
    [CAMPO_NOME]     AS NOME,
    [CAMPO_SETOR]    AS SETOR,
    [CAMPO_FUNCAO]   AS FUNCAO,
    [CAMPO_FILIAL]   AS FILIAL
FROM [TABELA_DE_FUNCIONARIOS]
-- WHERE [condição, se precisar]
