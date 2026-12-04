# Placar ao vivo — Copa DEST - Bisca & Truco

Sistema local de transmissão para uma TV, com uma tela separada para a organização. Inclui os 30 jogos do cronograma oficial (Bisca prioritária, duas mesas, três chaves por modalidade). Não precisa de internet, conta, hospedagem ou bibliotecas Python adicionais.

## 1. Como iniciar

### No Windows

1. Extraia **todo** o ZIP para uma pasta, por exemplo `copaDEST` (clique com o botão direito > **Extrair tudo…**). Não execute os arquivos de dentro do ZIP.
2. Certifique-se de ter o **Python 3** instalado (recomendado 3.9 ou superior). Caso não tenha, instale por [python.org/downloads](https://www.python.org/downloads/) marcando a opção **Add python.exe to PATH** durante a instalação (ou pela Microsoft Store).
3. Inicie o servidor de uma das duas formas:
   - **Atalho:** dê um duplo clique em `iniciar_windows.bat`.
   - **Terminal:** abra a pasta no Explorador de Arquivos, clique com o botão direito em um espaço vazio e selecione **Abrir no Terminal** (ou digite `cmd` na barra de endereço e pressione Enter). Depois execute:

     ```bat
     py -3 app.py
     ```

     *(Se `py` não for reconhecido, use `python app.py`.)*

4. Se o **Firewall do Windows** exibir um aviso, clique em **Permitir acesso** caso pretenda abrir a tela da TV em outro aparelho na mesma rede.
5. O terminal mostrará três links. Copie e abra o link **CONTROLE** no Chrome, Edge ou Firefox. Ele inclui uma chave privada de edição, que muda a cada inicialização. Não compartilhe esse link com o público.
6. Mantenha a janela do terminal aberta durante todo o evento. Para encerrar, pressione `Ctrl+C` ou feche o terminal.

### No Ubuntu / Linux

1. Extraia **todo** o ZIP para uma pasta, por exemplo `copaDEST`. Não execute os arquivos de dentro do ZIP.
2. Abra essa pasta no gerenciador de arquivos. Clique com o botão direito em um espaço vazio e selecione **Abrir no terminal**.
3. Execute:

   ```bash
   python3 app.py
   ```

   Se precisar instalar Python 3, use `sudo apt install python3` (instalação exige internet). Python 3.9 ou superior é recomendado. Alternativa: execute `bash iniciar.sh`.
4. O terminal mostrará três links. Abra o link **CONTROLE** no Chrome, Chromium ou Firefox. Ele inclui uma chave privada de edição, que muda a cada inicialização. Não compartilhe esse link com o público.
5. Mantenha o terminal aberto durante todo o evento. Para encerrar, pressione `Ctrl+C`.

## 2. Conectar a TV por HDMI

1. Conecte o cabo HDMI ao notebook e à TV; selecione a entrada HDMI correspondente no controle remoto.
2. Configure o modo de tela estendida (não espelhada) mantendo o notebook como monitor principal e usando a resolução nativa da TV (normalmente 1920 × 1080, em orientação horizontal):
   - **Windows:** pressione `Win + P` e selecione **Estender** (ajustes adicionais em **Configurações > Sistema > Tela**).
   - **Ubuntu:** abra **Configurações > Monitores**, selecione telas unidas/estendidas e confirme.
3. Na página de controle, clique em **Abrir tela da TV**. Caso abra uma aba, arraste-a para fora do navegador para criar uma janela independente.
4. Arraste essa janela para a TV. Clique em **Tela cheia** (ou use F11 no navegador). Selecione 100% de zoom (Ctrl+0). Se necessário, desative overscan na TV (opções como Ajustar à tela/Just Scan).
5. Volte ao notebook, sem fechar a janela da TV, para lançar os resultados. Desative a suspensão automática e o bloqueio de tela durante o evento; conecte o notebook à tomada.

A TV não mostra os controles de edição. Na tela pública, há quatro páginas alternadas a cada 15 segundos: placares, classificação de Bisca, classificação de Truco e semifinais/finais. Os placares ativos também aparecem nas outras páginas. Para fixar uma tela, saia da tela cheia, clique no nome da página e retorne à tela cheia. Clique em **Rotação** para reativar a alternância. Esc sai da tela cheia. Os botões ficam ocultos quando a tela cheia é acionada pelo botão da página (F11 pode mantê-los visíveis).

## 3. Alternativa: abrir diretamente no navegador da TV

Use somente se a TV tiver navegador compatível e estiver na mesma rede local do notebook. Digite na TV o link **TV (outro aparelho na rede)** mostrado no terminal. O servidor usa a porta 8765. Algumas redes institucionais isolam os dispositivos, impedindo essa conexão. Nesse caso, use HDMI. Não encaminhe portas do roteador nem exponha o sistema à internet. O controle de edição é protegido por uma chave temporária, mas o painel público pode ser acessado por pessoas na rede local.

## 4. Operação durante o campeonato

- Antes de começar: abra o controle e a TV; confira os confrontos, a modalidade e a mesa. O cronograma é indicativo, não bloqueia partidas pelo relógio.
- Iniciar: selecione um jogo (B01 = Bisca 01, T01 = Truco 01), insira 0 × 0 e clique em **Transmitir placar**. A partida ficará ao vivo.
- Durante a partida: use +1/− ou digite diretamente os pontos. Clique em **Transmitir placar** a cada atualização. A TV consulta o servidor aproximadamente a cada 1,2 segundo.
- Encerrar: insira o placar definitivo e clique em **Finalizar partida**. Não finalize partidas empatadas. Somente jogos finalizados contam para a classificação.
- Duas mesas: finalize a partida anterior antes de iniciar outra na mesma mesa. Selecione cada jogo separadamente para atualizá-lo.
- Corrigir: selecione o jogo, ajuste o placar e finalize novamente. **Limpar** remove o resultado após confirmação. Se uma correção mudar as duplas de uma fase eliminatória, o sistema solicita confirmação antes de limpar os resultados dependentes.
- Empate na classificação: número de vitórias, confronto direto se exatamente duas duplas empatadas em vitórias, saldo de pontos, pontos feitos e sorteio presencial. Se o sorteio for necessário para definir vagas, clique em **Registrar sorteio** na classificação e informe a ordem sorteada. Em empate de três ou mais, o primeiro desempate é o saldo.
- Semifinais: 1º A × 1º C; 1º B × 2º C. Após finalizar os grupos e resolver os empates relevantes, os nomes aparecem automaticamente. A final é preenchida depois das duas semifinais.
- Final: o sistema apresenta a dupla campeã quando o resultado final é registrado.

### Cronograma de referência

| Horário | Mesa 1 | Mesa 2 |
|---|---|---|
| 14h30 | B01 | B04 |
| 14h38 | B02 | T04 |
| 14h46 | B03 | B07 |
| 14h54 | T01 | T07 |
| 15h02 | T02 | B08 |
| 15h10 | T03 | T08 |
| 15h18 | B05 | B11 |
| 15h26 | B06 | B12 |
| 15h34 | B09 | B10 |
| 15h42 | B13 | B14 |
| 15h50 | B15 | Livre |
| 15h58 | T05 | T11 |
| 16h06 | T06 | T12 |
| 16h14 | T09 | T10 |
| 16h22 | T13 | T14 |
| 16h30 | T15 | Livre |

Blocos de oito minutos, encerramento previsto 16h38. A organização decide como lidar com atrasos e ausências. O painel não aplica W.O. ou substituições automaticamente.

## 5. Salvar, recuperar e exportar

O servidor grava `resultados.json` automaticamente na mesma pasta. Se fechar o navegador, abra novamente o endereço. Se reiniciar o servidor, os resultados continuam, mas use o novo link de controle. Faça cópias periódicas de `resultados.json` em outra pasta. Clique em **Exportar resultados** para baixar um CSV (UTF-8, separado por ponto e vírgula), que pode ser aberto no Excel ou LibreOffice Calc.

**Faça um ensaio antes do campeonato:** transmita um placar, confirme na TV, finalize, confira a classificação e exporte. Para limpar os dados de ensaio, encerre o servidor (Ctrl+C), renomeie `resultados.json` para `resultados_teste.json` e inicie de novo. Nunca apague os resultados reais sem backup.

## 6. Solução de problemas

- **Porta ocupada:** inicie com `python3 app.py 8766`; use os novos endereços exibidos.
- **TV não atualiza:** confira se o servidor continua aberto e recarregue a página. Se usar Wi-Fi, teste o link no próprio notebook; prefira HDMI se a rede impedir conexão.
- **Aparece erro de edição:** reabra o link CONTROLE mais recente; use somente uma tela de controle para evitar conflitos.
- **Nomes de semifinais ainda não definidos:** confira se todas as partidas dos grupos relevantes foram finalizadas e se há sorteio pendente.
- **Tela cortada:** use orientação horizontal, resolução nativa, zoom 100% e modo tela cheia. Se a TV recortar as bordas, ajuste o modo de imagem/overscan.

## 7. Arquivos

- `app.py`: servidor local e salvamento dos resultados.
- `index.html`: interfaces de controle e transmissão (HTML/CSS/JavaScript).
- `dados.json`: duplas, confrontos e cronograma.
- `iniciar.sh`, `iniciar_windows.bat`: atalhos para iniciar o servidor.
- `README.md`: este guia.
- `resultados.json`: criado no primeiro lançamento de placar; não vem no ZIP.

Nenhum e-mail da lista de presença foi incluído. Os placares começam vazios.
