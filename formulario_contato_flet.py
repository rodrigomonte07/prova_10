import flet as ft 

def main(pagina:ft.Page):

    def enviar_contato(e):
        if entrada_nome_contato.value and entrada_email_contato.value and entrada_mensagem_contato.value:
            resposta.value = "Contato enviado com sucesso"
            entrada_nome_contato.value = ""
            entrada_email_contato.value = ""
            entrada_mensagem_contato.value = ""
        else:
            resposta.value = "Por favor, preencha todos os campos."
        pagina.update()

    pagina.title = "FORMULÁRIO DE CONTATO"

    mensagem = ft.Text(value="CONTATO", bgcolor="#54635F", color="#E36F4D")

    entrada_nome_contato = ft.TextField(label="Nome do contato")
    entrada_email_contato = ft.TextField(label="E-mail")
    entrada_mensagem_contato = ft.TextField(label="Mensagem", multiline=True)
    botao = ft.ElevatedButton(text="Enviar", on_click= enviar_contato)

    resposta = ft.Text(value="")

    pagina.add(mensagem, entrada_nome_contato, entrada_email_contato, entrada_mensagem_contato, botao, resposta)
    

ft.app(target=main)







