import streamlit as st
import re
from collections import Counter

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="Fundamentos de NLP", layout="wide")
st.title("🧠 Laboratório de Processamento de Linguagem Natural (NLP)")
st.write("Resolução exercícios")

# --- DADOS AUXILIARES ---
STOPWORDS_PT = {"de", "a", "o", "que", "e", "do", "da", "em", "um", "para", "é", "com", "não", "uma", "os", "no", "se", "na", "por", "mais", "as", "dos", "como", "mas", "foi", "ao", "ele", "das", "tem", "à", "seu", "sua", "ou", "ser", "quando", "muito", "nos", "já", "está", "eu", "também", "só", "pelo", "pela", "até", "isso", "ela", "entre", "era", "depois", "sem", "mesmo", "aos", "ter", "seus", "quem", "nas", "me", "esse", "eles", "estão", "você", "tinha", "foram", "essa", "num", "nem", "suas", "meu", "às", "minha", "têm", "numa", "pelos", "elas", "havia", "seja", "qual", "será", "nós", "tenho", "lhe", "deles", "essas", "esses", "pelas", "este", "fosse", "dele", "tu", "te", "vocês", "vos", "lhes", "meus", "minhas", "teu", "tua", "teus", "tuas", "nosso", "nossa", "nossos", "nossas"}

# --- FUNÇÕES DE NLP ---
def clean_text(text):
    """Remove pontuação e converte para minúsculas."""
    return re.sub(r'[^\w\s]', '', text.lower())

def tokenize(text):
    """Separa o texto em palavras (tokens)."""
    return clean_text(text).split()

# --- TABS DOS EXERCÍCIOS ---
tabs = st.tabs([f"Ativ {i}" for i in range(1, 11)])

# ATIVIDADE 1
with tabs[0]:
    st.header("Atividade 1: Tokenização")
    st.markdown("PROBLEMÁTICA: Uma empresa recebe centenas de mensagens de clientes todos os dias. Ela precisa separar automaticamente o texto em palavras para facilitar a análise e organização das informações. TAREFA: Use tokenização para separar um texto em palavras individuais.")
    
    text_1 = st.text_area("Insira o texto para tokenizar:", "Olá! Esta é uma mensagem de teste para o sistema.", key="t1")
    if st.button("Executar Tokenização", key="b1"):
        resultado = tokenize(text_1)
        st.write("**Resultado:**")
        st.json(resultado)

# ATIVIDADE 2
with tabs[1]:
    st.header("Atividade 2: Frequência de Palavras")
    st.markdown("PROBLEMÁTICA: Um sistema de análise de dados precisa identificar quais palavras aparecem com mais frequência em avaliações de clientes para entender padrões de comportamento. TAREFA: Conte a frequência das palavras em um texto simples.")
    
    text_2 = st.text_area("Insira o texto:", "erro no sistema erro na tela sistema ruim", key="t2")
    if st.button("Contar Frequência", key="b2"):
        tokens = tokenize(text_2)
        freq = dict(Counter(tokens))
        st.write("**Resultado:**")
        st.json(freq)

# ATIVIDADE 3
with tabs[2]:
    st.header("Atividade 3: Detecção de Palavras Negativas")
    st.markdown("PROBLEMÁTICA: Um sistema de análise de dados precisa identificar quais palavras aparecem com mais frequência em avaliações de clientes para entender padrões de comportamento. TAREFA: Conte a frequência das palavras em um texto simples.")
    
    text_3 = st.text_area("Mensagem do cliente:", "O aplicativo deu um erro péssimo ontem.", key="t3")
    if st.button("Analisar Mensagem", key="b3"):
        tokens = tokenize(text_3)
        negativas = {"ruim", "péssimo", "erro", "horrível", "lento"}
        encontradas = [word for word in tokens if word in negativas]
        
        if encontradas:
            st.error(f"Alerta: Mensagem negativa detectada! Palavras: {', '.join(encontradas)}")
        else:
            st.success("Nenhuma palavra negativa detectada na mensagem.")

# ATIVIDADE 4
with tabs[3]:
    st.header("Atividade 4: Remoção de Stopwords")
    st.markdown("PROBLEMÁTICA: Em uma análise de textos, palavras como “de”, “a”, “o”, “para” não ajudam na interpretação e precisam ser removidas para melhorar a análise. TAREFA: Remova stopwords de um texto em português.")
    
    text_4 = st.text_area("Texto original:", "O sistema de pagamento é muito bom para a empresa.", key="t4")
    if st.button("Remover Stopwords", key="b4"):
        tokens = tokenize(text_4)
        tokens_limpos = [word for word in tokens if word not in STOPWORDS_PT]
        st.write("**Resultado:**")
        st.info(" ".join(tokens_limpos))

# ATIVIDADE 5
with tabs[4]:
    st.header("Atividade 5: Classificação de Sentimento")
    st.markdown("PROBLEMÁTICA: Uma equipe de marketing quer entender rapidamente se comentários de clientes são positivos ou negativos com base em palavras-chave. TAREFA: Crie um sistema simples de classificação de sentimento usando condicionais.")
    
    text_5 = st.text_area("Comentário:", "O produto é excelente e maravilhoso, mas o frete foi ruim.", key="t5")
    if st.button("Classificar", key="b5"):
        tokens = tokenize(text_5)
        pos_words = {"bom", "excelente", "ótimo", "maravilhoso", "gostei"}
        neg_words = {"ruim", "péssimo", "horrível", "erro", "odiei"}
        
        score = sum([1 for w in tokens if w in pos_words]) - sum([1 for w in tokens if w in neg_words])
        
        if score > 0:
            st.success("Sentimento: Positivo 🟢")
        elif score < 0:
            st.error("Sentimento: Negativo 🔴")
        else:
            st.warning("Sentimento: Neutro 🟡")

# ATIVIDADE 6
with tabs[5]:
    st.header("Atividade 6: Roteamento de Chatbot")
    st.markdown("PROBLEMÁTICA: Um chatbot precisa identificar palavras-chave dentro de uma frase para direcionar o cliente para o setor correto. TAREFA: Crie uma lógica que detecte palavras como “cancelar”, “erro” e “pagamento”.")
    
    text_6 = st.text_area("O que você precisa?", "Quero cancelar meu plano devido a um erro no pagamento.", key="t6")
    if st.button("Direcionar", key="b6"):
        tokens = tokenize(text_6)
        if "pagamento" in tokens or "fatura" in tokens:
            st.info("Direcionando para: **Setor Financeiro** 💰")
        elif "cancelar" in tokens or "cancelamento" in tokens:
            st.info("Direcionando para: **Setor de Retenção** 📞")
        elif "erro" in tokens or "bug" in tokens:
            st.info("Direcionando para: **Suporte Técnico** 🛠️")
        else:
            st.info("Direcionando para: **Atendimento Geral** 🤖")

# ATIVIDADE 7
with tabs[6]:
    st.header("Atividade 7: Análise de Reclamações")
    st.markdown("PROBLEMÁTICA: Um analista quer saber quais palavras mais aparecem em reclamações de clientes para melhorar o produto. TAREFA: Crie um código que identifique as palavras mais frequentes em um texto de reclamação.")
    
    text_7 = st.text_area("Texto da Reclamação:", "O aplicativo trava muito. Trava toda hora que tento abrir. Aplicativo ruim.", key="t7")
    if st.button("Analisar Reclamação", key="b7"):
        tokens = tokenize(text_7)
        tokens_uteis = [w for w in tokens if w not in STOPWORDS_PT]
        freq = Counter(tokens_uteis).most_common(5)
        
        st.write("**Top 5 Palavras Mais Frequentes:**")
        st.table([{"Palavra": p, "Contagem": c} for p, c in freq])

# ATIVIDADE 8
with tabs[7]:
    st.header("Atividade 8: Classificador de Suporte vs Financeiro")
    st.markdown("PROBLEMÁTICA: Uma empresa quer classificar mensagens automaticamente em “suporte técnico” ou “financeiro” com base em palavras específicas. TAREFA: Crie regras condicionais simples para classificar mensagens.")
    
    text_8 = st.text_area("Mensagem:", "Minha nota fiscal não foi gerada no sistema.", key="t8")
    if st.button("Classificar Mensagem", key="b8"):
        texto_limpo = clean_text(text_8)
        fin_keywords = ["boleto", "pagamento", "cartão", "nota fiscal", "fatura"]
        sup_keywords = ["erro", "senha", "login", "trava", "tela", "sistema"]
        
        if any(kw in texto_limpo for kw in fin_keywords):
            st.success("Categoria: **Financeiro**")
        elif any(kw in texto_limpo for kw in sup_keywords):
            st.warning("Categoria: **Suporte Técnico**")
        else:
            st.info("Categoria: **Outros**")

# ATIVIDADE 9
with tabs[8]:
    st.header("Atividade 9: Limpeza e Normalização")
    st.markdown("PROBLEMÁTICA: Um sistema de IA precisa limpar textos removendo pontuação e deixando apenas palavras relevantes para análise. TAREFA: Remova pontuação e normalize um texto letras minúsculas).")
    
    text_9 = st.text_area("Texto sujo:", "Olá!!! Tudo BEM? Este texto tem, MUITA, pontuação...", key="t9")
    if st.button("Limpar Texto", key="b9"):
        resultado = clean_text(text_9)
        st.write("**Texto Limpo:**")
        st.code(resultado)

# ATIVIDADE 10
with tabs[9]:
    st.header("Atividade 10: Pipeline de Análise Básica")
    st.markdown("PROBLEMÁTICA: Uma empresa quer entender o conteúdo de avaliações de produtos para identificar se os clientes estão satisfeitos ou insatisfeitos sem leitura manual. TAREFA: Combine tokenização + condicional para analisar sentimento básico de um texto")
    
    text_10 = st.text_area("Avaliação do Produto:", "O design é maravilhoso e bonito, mas a bateria é péssima e dura pouco.", key="t10")
    if st.button("Analisar Pipeline", key="b10"):
        # Pipeline
        texto_limpo = clean_text(text_10)
        tokens = texto_limpo.split()
        tokens_sem_stop = [w for w in tokens if w not in STOPWORDS_PT]
        
        pos_words = {"maravilhoso", "bonito", "bom", "excelente"}
        neg_words = {"péssima", "ruim", "pouco", "lento"}
        
        encontradas_pos = [w for w in tokens_sem_stop if w in pos_words]
        encontradas_neg = [w for w in tokens_sem_stop if w in neg_words]
        
        satisfacao = "Satisfeito" if len(encontradas_pos) > len(encontradas_neg) else "Insatisfeito" if len(encontradas_neg) > len(encontradas_pos) else "Neutro"
        
        relatorio = {
            "Total Tokens Úteis": len(tokens_sem_stop),
            "Palavras Positivas Encontradas": encontradas_pos,
            "Palavras Negativas Encontradas": encontradas_neg,
            "Status Final": satisfacao
        }
        
        st.write("**Relatório de Avaliação:**")
        st.json(relatorio)