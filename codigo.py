import pyautogui
import time

pyautogui.PAUSE = 0.5
# pyautogui.click -> clica em um objeto
# pyautogui.press -> pressiona uma tecla
# pyautogui.write -> escreve um texto


# passo 1 - Entrar no sistema da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login
# abrir o chrome 
# digitar o site

pyautogui.press("win")
pyautogui.write("crhome")
pyautogui.press("enter")
pyautogui.click(x=196, y=80)
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# esperar 3 segundos para carregar o site
time.sleep(3)

# passo 2 - fazer o login
pyautogui.click(x=593, y=510)
pyautogui.write("seuemail@gmail.com")
pyautogui.press("tab")
pyautogui.write("minhasenha")
pyautogui.press("tab")
pyautogui.press("enter")

# espera de 3 segundos

time.sleep(2)

# passo 3 - importar a base de dados 

import pandas 

tabela = pandas.read_csv("produtos.csv")

# tabela é a variavel criada para armazenar a base de dados

# passo 4 - cadastrar os produtos 

for linha in tabela.index: # para cada linha da minha tabela faca:  #index é cada numero da linha
    pyautogui.click(x=600, y=362)

    codigo = tabela.loc[linha , "codigo"]
    pyautogui.write(codigo)
    pyautogui.press("tab")

    marca = tabela.loc[linha , "marca"]
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = tabela.loc[linha , "tipo"]
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria =str(tabela.loc[linha, "categoria"])  # precisa transformar em texto a categoria  string= texto  str()
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco_unitario = str(tabela.loc[linha , "preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")
    custo = str(tabela.loc[linha , "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    obs = str(tabela.loc[linha , "obs"])
    
    if obs != "nan":    # essa condição é para que não cadastre NaN (not a Number) somente se houver observação 2   19.95 
       pyautogui.write(obs)
    
    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(10000)

# passo 5 - repetir o cadastro com todos


