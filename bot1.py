print("🎮: Olá! Eu sou o LoLBot, seu assistente de League of Legends.")
print("Digite 'sair' para encerrar a conversa.\n")

while True:
    pergunta = input("Você: ").strip().lower()

    if pergunta == "sair":
        print("LoLBot: Até mais! Boa sorte nas partidas! 🏆")
        break

    # Respostas pré-definidas
    elif "campeão" in pergunta or "personagem" in pergunta:
        print("🎮: Em LoL, os campeões são os personagens jogáveis. Cada um tem habilidades únicas e estilos diferentes de jogo.")

    elif "função" in pergunta or "lane" in pergunta or "rota" in pergunta:
        print("🎮: Existem 5 funções principais: Topo, Selva, Meio, Atirador (ADC) e Suporte. Cada uma tem um papel específico na equipe.")

    elif "objetivo" in pergunta or "como vencer" in pergunta:
        print("🎮: O objetivo do jogo é destruir o Nexus inimigo, localizado na base adversária. Para isso, é preciso avançar pelas rotas, destruir torres e trabalhar em equipe.")

    elif "barão" in pergunta or "dragão" in pergunta:
        print("🎮: Barão e Dragões são objetivos épicos. Eles dão bônus poderosos para a equipe que os derrota. Controle de visão é essencial para conquistá-los.")

    elif "elo" in pergunta or "ranked" in pergunta:
        print("🎮: O sistema de ranqueadas vai de Ferro até Desafiante. Ganhar partidas em modo ranqueado faz você subir de elo.")

    elif "build" in pergunta or "itens" in pergunta:
        print("🎮: A build é a combinação de itens que você compra durante o jogo. Ela deve ser adaptada à situação da partida e ao campeão que está jogando.")

    elif "skins" in pergunta or "aparência" in pergunta:
        print("🎮: Skins mudam a aparência dos campeões e podem ter efeitos visuais e sonoros diferentes. Elas são apenas cosméticas e não afetam o desempenho no jogo.")

    else:
        print("🎮: Hmmm... não entendi. Tente perguntar sobre campeões, funções, objetivos, barão, elo, builds ou skins.")
