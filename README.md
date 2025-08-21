# BOOTCAMP - PYTHON

- Instalar o pip    
    `sudo apt install pip`
- Instalar o pyenv     
    `curl -fsSL https://pyenv.run | bash`
    
- Instalar o Poetry     
    `pip install poetry`

## **Comandos do Poetry**
- Coloca o poetry na gestão do ambiente virtual 
    `poetry config virtualenvs.in-project true`
    
- Use `poetry init` para criar um `pyproject.toml`.
    
- Informar ao poetry a versao do python para o ambiente virtual 
    `poetry env use 3.12`
    
- Use `poetry add <pacote>` para adicionar dependências.
    
- Use `poetry env activate` copiar o resultado para entrar no ambiente do projeto ou `poetry run <comando>` para executar comandos.

