-- Produtos com estoque abaixo do mínimo
SELECT
    id_produto,
    nome_produto,
    categoria,
    quantidade_estoque,
    quantidade_minima,
    unidade,
    fornecedor,
    status
FROM estoque
WHERE quantidade_estoque < quantidade_minima
ORDER BY quantidade_estoque ASC, nome_produto ASC;

-- Valor total do estoque por categoria
SELECT
    categoria,
    SUM(quantidade_estoque * preco_unitario) AS valor_total_estoque
FROM estoque
GROUP BY categoria
ORDER BY valor_total_estoque DESC, categoria ASC;

-- Produtos ordenados do maior para o menor valor unitário
SELECT
    id_produto,
    nome_produto,
    categoria,
    preco_unitario,
    quantidade_estoque,
    unidade,
    fornecedor
FROM estoque
ORDER BY preco_unitario DESC, nome_produto ASC;

-- Quantidade total de itens por linha de produção
SELECT
    linha_producao,
    SUM(quantidade_estoque) AS quantidade_total_itens
FROM estoque
GROUP BY linha_producao
ORDER BY quantidade_total_itens DESC, linha_producao ASC;

-- Fornecedores com mais produtos cadastrados
SELECT
    fornecedor,
    COUNT(*) AS total_produtos_cadastrados
FROM estoque
GROUP BY fornecedor
ORDER BY total_produtos_cadastrados DESC, fornecedor ASC;

-- Produtos atualizados mais recentemente
SELECT
    id_produto,
    nome_produto,
    categoria,
    quantidade_estoque,
    fornecedor,
    ultima_atualizacao
FROM estoque
ORDER BY ultima_atualizacao DESC, nome_produto ASC;

-- Resumo geral do estoque
SELECT
    COUNT(*) AS total_produtos,
    SUM(quantidade_estoque) AS quantidade_total_itens,
    SUM(quantidade_estoque * preco_unitario) AS valor_total_estoque,
    SUM(CASE WHEN quantidade_estoque < quantidade_minima THEN 1 ELSE 0 END) AS produtos_abaixo_do_minimo,
    COUNT(DISTINCT categoria) AS total_categorias,
    COUNT(DISTINCT fornecedor) AS total_fornecedores,
    MAX(ultima_atualizacao) AS ultima_atualizacao_mais_recente
FROM estoque;
