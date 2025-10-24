def chatbot_trivial():
    "Um chatbot simples em Python que responde a perguntas triviais."
   # O coração do chatbot: um dicionário que mapeia palavras-chave/frases
    # a respostas. A chave é o padrão esperado (em minúsculas)
    # e o valor é a resposta.

    resposta_padrao = {"oi": "Olá! Que bom te ver por aqui. Como posso ajudar hoje?",
        "ola": "Olá! Que bom te ver por aqui. Como posso ajudar hoje?",
        "tudo bem": "Estou ótimo, obrigado por perguntar! Sou um programa de computador, então estar 'bem' é meu estado padrão. E você, como está?",
        "como vai": "Vou bem, obrigado! Estou pronto para responder o que você quiser. E você?",
        "o que fez hoje": "Hoje? Eu processei alguns dados, respondi a algumas perguntas e garanti que meu código esteja funcionando perfeitamente. Nenhuma aventura emocionante para um código, hehe. O que você fez de interessante?",
        "o que voce e": "Eu sou um assistente de IA, um programa de computador projetado para ajudar e responder às suas perguntas. Pense em mim como uma biblioteca digital.",
        "seu nome": "Eu não tenho um nome, mas você pode me chamar de 'bot' ou apenas de 'assistente'. Qual é o seu nome?",
        "tchau": "Até logo! Foi um prazer conversar com você. Volte sempre!",
        "adeus": "Tchau! Foi um prazer conversar com você. Tenha um ótimo dia!",} 

        while True:
            #pede entrada ao usuário
            entrada_ususario = input("voce").strip()

            #converte a entrada para minúscula para facilitar a correspondencia
            entrada_processada = entrada_usuario.lower()

            #1. verifica as condiçoes de saida
            if entrada_processada in ["sair", "tchau", "adeus"]:
                print("bot: até logo! foi um prazer conversar com voce.")
                break

            # 2.procura por correspondencias no dicionário
            resposta_ encontrada = False
            for chave, resposta in resposta_padrao.items():
                #a chave é verificada se está cintida na entrada do usuário
                #ex: se o usiario desser: "rudo bem por aqui", a chave "tudo bem"
                # será encontrada.
                if chave in entrada_processada:
                    print(f"bot: {resposta}")
                    resposta_encontrada = True
                    break #encontrou uma resposta, para o loop e volta a pedir nova entrada

                #3. se nenhuma correspondencia fo encontrada, fornece uma resposa padrão
                if not resposta_encontrada.
                print("bot: desculpe, nao entendi essa pergunta. voce pode tentar reformular, por favor?")

            # chama a funçao principal para iniciar o chatbot
            if __name__ == "__main__":
                chatbot_trivial()