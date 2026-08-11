PERGUNTAS = {
    "liga": "O computador liga (aparece algum sinal de energia)? (s/n): ",
    "luz_acende": "Alguma luz do gabinete ou da fonte acende? (s/n): ",
    "tela_exibe_algo": "O monitor exibe alguma imagem? (s/n): ",
    "faz_barulho_estranho": "O computador faz barulhos estranhos (cliques, tique-taque)? (s/n): ",
    "trava_frequentemente": "O computador trava com frequência durante o uso? (s/n): ",
    "tela_azul": "Já apareceu tela azul ou erro grave de sistema? (s/n): ",
    "superaquece": "O computador esquenta muito ou desliga sozinho por calor? (s/n): ",
    "lento_abrir_programas": "Os programas demoram muito para abrir? (s/n): ",
    "sem_internet": "O computador está sem conexão à internet? (s/n): ",
    "ventoinha_barulhenta": "A ventoinha/cooler está muito barulhenta? (s/n): ",
    "reinicia_sozinho": "O computador reinicia sozinho aleatoriamente? (s/n): ",
}

def perguntar_sim_nao(texto):
    while True:
        resposta = input(texto).strip().lower()
        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "nao", "não"):
            return False
        print("Por favor, responda com 's' para sim ou 'n' para não.")


def coletar_fatos():
    fatos = {}
    print("Responda as perguntas abaixo sobre o problema observado.\n")
    for chave, pergunta in PERGUNTAS.items():
        fatos[chave] = perguntar_sim_nao(pergunta)
    return fatos


def avaliar_regras(fatos):
    regras_disponiveis = []

    if (not fatos["liga"] and not fatos["luz_acende"]):
        regras_disponiveis.append((
            "R1",
            "Erro na fonte",
            "Tente verificar a fonte de alimentção se não está com nenhum problema.",
            2
        ))

    if (not fatos["liga"]) and fatos["luz_acende"]:
        regras_disponiveis.append((
            "R2",
            "Possível defeito na placa-mãe ou no botão liga/desliga",
            "Verifique os conectores do painel frontal e, se possível, teste a placa-mãe em bancada.",
            2
        ))

    if fatos["liga"] and (not fatos["tela_exibe_algo"]):
        regras_disponiveis.append((
            "R3",
            "Placa de video com defeito ou monito com defeito",
            "Erro na placa de vídeo ou monitor, tente verificar se há algo errado.",
            2
        ))

    if fatos["liga"] and fatos["tela_azul"]:
        regras_disponiveis.append((
            "R4",
            "Erro de software provavelmente",
            "Tente reiniciar novamente, caso não funcione, procure um técnico.",
            2
        ))

    if fatos["superaquece"] and fatos["trava_frequentemente"]:
        regras_disponiveis.append((
            "R5",
            "Sujeira extrema",
            "Superaquecimento, faça uma limpeza interna",
            2
        ))

    if fatos["sem_internet"]:
        regras_disponiveis.append((
            "R6",
            "Problema de rede no driver ou talvez na placa de rede",
            "Verifique se os drivers estão atualizados, e se a placa de rede está conecatada corretamente.",
            1
        ))

    if fatos["faz_barulho_estranho"]:
        regras_disponiveis.append((
            "R7",
            "Problema mecânico no HD provavelmente",
            "Faça backup e troque de HD o quanto antes",
            1
        ))

    if fatos["lento_abrir_programas"] and (not fatos["superaquece"]):
        regras_disponiveis.append((
            "R8",
            "Disco pode está cheio",
            "Tente fazer uma limpeza no armazenamento do computador para solucionar.",
            1
        ))


    return regras_disponiveis

def gerar_diagnostico(fatos):
    regras_disparadas = avaliar_regras(fatos)

    if not regras_disparadas:
        print("\n[RESULTADO] Não há informações suficientes para chegar a uma "
                "conclusão. Os sintomas informados não se encaixam em nenhuma "
                "regra conhecida pelo sistema. Recomenda-se buscar um técnico "
                "para uma análise mais detalhada.")
        return

    regras_disparadas.sort(key=lambda r: r[3], reverse=True)
    maior_especificidade = regras_disparadas[0][3]

    diagnosticos_principais = [r for r in regras_disparadas if r[3] == maior_especificidade]

    print(f"\n[RESULTADO] {len(regras_disparadas)} regra(s) foram disparadas com os sintomas informados.")

    if len(regras_disparadas) > 1:
        print("Como mais de uma regra se aplica a este caso, o sistema prioriza "
                "a(s) regra(s) mais específica(s) (que combinam mais sintomas):\n")

    print("Diagnóstico mais provável")
    for regra_id, diagnostico, solucao, _ in diagnosticos_principais:
        print(f"- [{regra_id}] {diagnostico}")
        print(f"  Solução sugerida: {solucao}")

    outras = [r for r in regras_disparadas if r[3] != maior_especificidade]
    if outras:
        print("\nOutras possibilidades (menos específicas)")
        for regra_id, diagnostico, solucao, _ in outras:
            print(f"- [{regra_id}] {diagnostico}")
            print(f"  Solução sugerida: {solucao}")



def main():
    fatos = coletar_fatos()
    gerar_diagnostico(fatos)


if __name__ == "__main__":
    main()