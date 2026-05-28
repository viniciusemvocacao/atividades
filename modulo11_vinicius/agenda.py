 




import sqlite3

def criar_banco():
    conexao = sqlite3.connect("agenda.db")
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contatos (
            dia INTEGER PRIMARY KEY AUTOINCREMENT,
            mes TEXT NOT NULL,
            hora TEXT NOT NULL
        )
    """)
    conexao.commit()
criar_banco()


def add_data():
    
    dia = input("Digite o dia: ")
    mes = input("Digite o Mes: ")
    hora = input("Digite a Hora: ")
    



while True:
 


 print("\n===AGENDA===")

 print("1 - Adicinar data")
 print('2 - Deletar data')
 print('3 - Editar data')
 print('4 - Listar datas')
 print('0 - sair')

 escolha_menu = input("Escolha uma opção:") 
 
 if escolha_menu == '1':
    add_data()


 

 


 