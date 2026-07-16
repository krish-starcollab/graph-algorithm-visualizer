import streamlit as st
import pandas as pd
import plotly.express as px
import time
import random
import heapq

# ==========================================
# 1. BACKEND: ALGORITHMS & DATA STRUCTURES
# ==========================================

def generate_graph(V, density):
    """Generates both an Adjacency Matrix and Adjacency List for fair testing."""
    matrix = [[0] * V for _ in range(V)]
    adj_list = [[] for _ in range(V)]
    
    for i in range(V):
        for j in range(V):
            if i != j:
                if random.random() < density:
                    weight = random.randint(1, 50)
                    matrix[i][j] = weight
                    adj_list[i].append((j, weight))
    return matrix, adj_list

def dijkstra_array(matrix, src, V):
    dist = [float('inf')] * V
    dist[src] = 0
    visited = [False] * V
    
    for _ in range(V):
        u = -1
        min_d = float('inf')
        for i in range(V):
            if not visited[i] and dist[i] < min_d:
                min_d = dist[i]
                u = i
                
        if u == -1: break 
        visited[u] = True
        
        for v in range(V):
            weight = matrix[u][v]
            if weight > 0 and not visited[v]:
                if dist[u] + weight < dist[v]:
                    dist[v] = dist[u] + weight
    return dist

def dijkstra_min_heap(adj_list, src, V):
    dist = [float('inf')] * V
    dist[src] = 0
    pq = [(0, src)] 
    
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]: continue
            
        for v, weight in adj_list[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))
    return dist

def floyd_warshall(matrix, V):
    dist = [[float('inf')] * V for _ in range(V)]
    for i in range(V):
        for j in range(V):
            if i == j:
                dist[i][j] = 0
            elif matrix[i][j] != 0:
                dist[i][j] = matrix[i][j]
                
    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist

def measure_execution_time(func, *args):
    start_time = time.perf_counter()
    func(*args)
    end_time = time.perf_counter()
    return max((end_time - start_time) * 1000, 0.001) # Use min 0.001ms so Log Scale doesn't break on zero

# ==========================================
# 2. FRONTEND: ELEGANT UI & VISUALIZATIONS
# ==========================================

st.set_page_config(page_title="Algorithm Evaluator Pro", page_icon="🛣️", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
    <style>
    .stApp { background-color: #F9F9F6; color: #4A4A4A; font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; }
    [data-testid="stSidebar"] { background-color: #F0F0EE; border-right: 1px solid #E2E2E0; }
    div[data-testid="metric-container"] { background-color: #FFFFFF; border: 1px solid #EBEBEB; padding: 20px; border-radius: 15px; box-shadow: 0px 4px 15px rgba(0, 0, 0, 0.03); }
    h1, h2, h3 { color: #5C6B73; font-weight: 400; }
    .stTabs [data-baseweb="tab-list"] { gap: 24px; }
    .stTabs [data-baseweb="tab"] { height: 50px; white-space: pre-wrap; background-color: transparent; border-radius: 4px 4px 0px 0px; gap: 1px; padding-top: 10px; padding-bottom: 10px; color: #5C6B73; font-weight: bold;}
    .stTabs [aria-selected="true"] { color: #AEC6CF !important; border-bottom: 3px solid #AEC6CF !important; }
    </style>
""", unsafe_allow_html=True)

PASTEL_COLORS = ['#AEC6CF', '#F49AC2', '#77DD77']

st.title("🛣️ Shortest Path Performance Evaluator")
st.markdown("Analyzing the performance of **Greedy** (Dijkstra) vs **Dynamic Programming** (Floyd-Warshall) across varying sizes and densities.")
st.divider()

st.sidebar.title("Configuration Panel")
test_mode = st.sidebar.radio("Select Execution Mode:", ["Custom Single Test", "Automated Scalability Benchmark"])

if test_mode == "Custom Single Test":
    st.sidebar.header("⚙️ Graph Parameters")
    V = st.sidebar.number_input("Number of Vertices (V)", min_value=10, max_value=2000, value=250, step=50)
    density = st.sidebar.slider("Graph Density", min_value=0.1, max_value=1.0, value=0.3, step=0.1, help="0.1 is Sparse, 0.9 is highly Dense")
    run_btn = st.sidebar.button("🚀 Run Evaluation", type="primary", use_container_width=True)
else:
    st.sidebar.header("⚙️ Benchmark Settings")
    density = st.sidebar.slider("Graph Density for Benchmark", min_value=0.1, max_value=1.0, value=0.5, step=0.1)
    st.sidebar.info("Tests ranges: 10-50, 100-500, and 1000+ vertices.")
    run_btn = st.sidebar.button("📊 Run Full Benchmark", type="primary", use_container_width=True)

chart_layout = dict(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#5C6B73'), margin=dict(l=40, r=40, t=40, b=40))

if not run_btn:
    st.info("👈 Configure your settings in the sidebar and click the button to start the evaluation.")
else:
    tab1, tab2, tab3 = st.tabs(["⏱️ Execution Results", "📈 Scalability Plots", "💡 Analysis & Insights"])
    
    if test_mode == "Custom Single Test":
        with st.spinner(f"Generating Graph with {V} vertices..."):
            matrix, adj_list = generate_graph(V, density)
            
        with st.spinner("Executing Algorithms..."):
            time_d_array = measure_execution_time(dijkstra_array, matrix, 0, V)
            time_d_heap = measure_execution_time(dijkstra_min_heap, adj_list, 0, V)
            
            if V > 500:
                time_fw = None
                fw_label = "Skipped (V > 500)"
            else:
                time_fw = measure_execution_time(floyd_warshall, matrix, V)
                fw_label = f"{time_fw:.2f} ms"

        with tab1:
            st.subheader(f"Performance for V={V}, Density={density*100:.0f}%")
            col1, col2, col3 = st.columns(3)
            col1.metric("Dijkstra (Array)", f"{time_d_array:.2f} ms", "Greedy")
            col2.metric("Dijkstra (Min Heap)", f"{time_d_heap:.2f} ms", "Greedy")
            col3.metric("Floyd-Warshall (Matrix)", fw_label, "Dynamic Prog.")
            
            if time_fw:
                df_res = pd.DataFrame({
                    "Algorithm": ["Dijkstra (Array)", "Dijkstra (Min Heap)", "Floyd-Warshall"],
                    "Time (ms)": [time_d_array, time_d_heap, time_fw]
                })
                # ADDED LOG_Y=TRUE HERE
                fig = px.bar(df_res, x="Algorithm", y="Time (ms)", color="Algorithm", title="Execution Time Comparison (Logarithmic Scale)", color_discrete_sequence=PASTEL_COLORS, log_y=True)
                fig.update_layout(**chart_layout)
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("Floyd-Warshall execution skipped to prevent crashing due to O(V³) complexity on 1000+ graph.")

        with tab2:
            st.info("Switch to 'Automated Scalability Benchmark' in the sidebar to generate plots across varying graph sizes.")

    elif test_mode == "Automated Scalability Benchmark":
        with tab1:
            st.info("Execution results are aggregated in the Scalability Plots tab.")
            
        with tab2:
            st.subheader(f"Scalability Analysis (Density: {density*100:.0f}%)")
            
            benchmark_sizes = [10, 50, 100, 250, 500, 1000, 1200]
            results = []
            
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for i, size in enumerate(benchmark_sizes):
                status_text.text(f"Testing V={size}...")
                matrix, adj_list = generate_graph(size, density)
                
                t_arr = measure_execution_time(dijkstra_array, matrix, 0, size)
                t_heap = measure_execution_time(dijkstra_min_heap, adj_list, 0, size)
                
                results.append({"Vertices": size, "Time (ms)": t_arr, "Algorithm": "Dijkstra (Array)"})
                results.append({"Vertices": size, "Time (ms)": t_heap, "Algorithm": "Dijkstra (Min Heap)"})
                
                if size <= 500:
                    t_fw = measure_execution_time(floyd_warshall, matrix, size)
                    results.append({"Vertices": size, "Time (ms)": t_fw, "Algorithm": "Floyd-Warshall"})
                
                progress_bar.progress((i + 1) / len(benchmark_sizes))
            
            status_text.text("Benchmark Complete!")
            
            df_bench = pd.DataFrame(results)
            # ADDED LOG_Y=TRUE HERE
            fig_line = px.line(df_bench, x="Vertices", y="Time (ms)", color="Algorithm", markers=True, 
                               title="Execution Time vs. Graph Size (Logarithmic Scale Y-Axis)", 
                               color_discrete_sequence=PASTEL_COLORS, log_y=True)
            
            fig_line.update_layout(**chart_layout, hovermode="x unified")
            fig_line.update_xaxes(showgrid=False)
            fig_line.update_yaxes(gridcolor='#EBEBEB')
            st.plotly_chart(fig_line, use_container_width=True)
            
            st.success("✨ Notice the Logarithmic Scale on the left! It allows you to see the tiny milliseconds of Dijkstra alongside the huge execution times of Floyd-Warshall.")

    with tab3:
        st.subheader("💡 Assignment Discussion Points")
        st.markdown("#### 1. Arrays vs. Min-Heaps in Dijkstra")
        st.write("* **Arrays:** Computing the minimum distance takes `O(V)` in every iteration, leading to an overall complexity of `O(V²)`. \n* **Min-Heaps:** Finding the minimum distance takes `O(log V)`, yielding an overall complexity of `O((V+E)log V)`. Min-Heap drastically outperforms the Array.")
        st.markdown("#### 2. Graph Density Impact")
        st.write("* **Sparse Graphs:** Dijkstra with Min-Heap is highly efficient because `E` is small.\n* **Dense Graphs:** As `E` approaches `V²`, the gap narrows slightly, but Min-Heap remains superior.")
        st.markdown("#### 3. Greedy vs Dynamic Programming")
        st.write("* **Dijkstra (Greedy):** Solves the *Single-Source* shortest path locally. It scales linearly/logarithmically.\n* **Floyd-Warshall (Dynamic Programming):** Solves *All-Pairs* paths globally. Its `O(V³)` complexity creates a massive bottleneck.")
        st.markdown("#### 4. Can we use an Adjacency List for Floyd-Warshall?")
        st.write("**Technically yes, but practically no.** Floyd-Warshall fundamentally requires constant-time `O(1)` random access to edge weights. If you use an adjacency list, finding an edge takes `O(V)` in the worst case, pushing the complexity to a disastrous `O(V⁴)`.")