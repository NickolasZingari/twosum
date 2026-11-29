# Two Sum

Implementação em Python da solução para o problema **Two Sum** em [`twosum.py`](./twosum.py).

## Descrição

Dado um array de inteiros `nums` e um inteiro `target`, o método `Solution.twoSum(nums, target)` retorna os índices dos dois números cuja soma é igual a `target`.

## Estrutura do repositório

- `twosum.py`: Implementação da classe `Solution` e do método `twoSum`.
- `test_twosum.py`: Testes unitários usando `unittest` (biblioteca padrão do Python).
- `pyproject.toml`: Metadados do projeto e configuração de testes.
- `.github/workflows/tests.yml`: Pipeline de CI no GitHub Actions para executar os testes automaticamente.

## Como usar

```python
from twosum import Solution

sol = Solution()
print(sol.twoSum([2, 7, 11, 15], 9))  # [0, 1]
```

## Executando os testes

Com `unittest` (não requer dependências externas):

```bash
python -m unittest discover -v
```

Ou diretamente:

```bash
python test_twosum.py -v
```
