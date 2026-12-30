"""Literal terms for the bilingual project index, scoped to each organization.

The first entries keep the order and labels of the curated sections. English
phrases use spaces because the matcher normalizes slug separators. Only include
terms that can identify a topic on their own, even in a short project title.
"""

EXISTING = {
    "AI": ("memory", "training", "inference", "attention", "decisions"),
    "Math": ("matrix", "puzzles", "geometry"),
    "Physics": ("light", "orbits"),
}

# Each entry holds the English heading, Chinese heading and accepted phrases.
# "attention" covers audits and distillation, not every use of attention.
TOPICS = {
    "AI": {
        "memory": ("Model memory", "模型记忆", (
            "model memory", "associative memory", "associative recall", "linear memory",
            "first symbol memory", "long context recall", "memory retrieval", "residual mixer",
            "residual freshness", "robust latest read", "single score memory",
            "softmax branch survival", "short menu attention", "mixture of softmaxes",
            "shared softmax", "query replay", "模型记忆", "联想记忆", "联想回忆", "线性记忆", "长上下文记忆",
            "残差混合器", "记住第一个符号",
        )),
        "training": ("Training", "训练与更新", (
            "training batch", "training batches", "adam updates", "adam update",
            "训练批次", "adam 恢复", "adam 更新", "恢复训练",
            "neuron screening", "shallow neural networks", "hidden unit selection",
            "神经元筛选", "浅层神经网络", "隐藏单元选择",
            "model training", "training dynamics", "training targets", "gradient descent",
            "optimizer state", "adam optimizer", "adam checkpoint", "adam restart",
            "adam subspace", "checkpoint compression", "model merging", "lora merging",
            "lora merge", "fine tuning", "grpo", "maxrl", "模型训练", "训练动态", "训练目标", "梯度下降",
            "优化器状态", "模型合并", "参数微调", "模型微调",
        )),
        "inference": ("Inference", "推理与部署", (
            "batched inference", "batch inference", "inference time", "inference serving",
            "批量推理", "推理服务", "推理延迟", "token reuse", "finite label selection", "词元复用",
            "model inference", "distributed inference", "llm inference", "inference latency",
            "model serving", "model deployment", "model quantization", "kv cache",
            "speculative decoding", "top p sampling", "nucleus sampling", "expert placement",
            "moe placement", "moe routing", "moe sign feedback", "parallel sampling",
            "selective recompute", "selective recomputation", "模型推理", "分布式推理", "推理加速", "模型部署",
            "模型量化", "推测解码", "专家部署", "专家路由", "并行采样", "选择性重算",
        )),
        "attention": ("Verification", "核验与蒸馏", (
            "attention visibility", "attention mask", "attention masks", "attention audit",
            "knowledge distillation", "model distillation", "distillation span",
            "tokenizer alignment", "masked order audit", "unmasking order",
            "softmax tail mass", "注意力可见性", "注意力掩码", "知识蒸馏", "模型蒸馏", "分词器对齐", "填词顺序", "蒸馏核验",
        )),
        "decisions": ("Decisions", "信息与决策", (
            "decision theory", "sequential decision making", "adaptive sampling",
            "active learning", "value of information", "failure records", "plan checks",
            "record linkage", "source count audits", "permutation composition",
            "unbiased weighted summation", "决策理论", "序贯决策", "自适应采样", "主动学习", "决策信息", "失败记录",
            "record matching", "shared witness", "实体匹配", "来源计数", "置换复合",
        )),
        "robotics": ("Robotics", "机器人学", (
            "robotics", "robot learning", "robot control", "robot navigation", "robot arm",
            "robotic manipulation", "robot grasping", "robot motion planning", "legged robots",
            "robotic arm", "机器人学", "机器人控制", "机器人导航", "机器人抓取", "机器人学习", "机械臂", "机械手抓取",
        )),
        "vision": ("Computer vision", "计算机视觉", (
            "computer vision", "image classification", "image segmentation",
            "object detection", "semantic segmentation", "instance segmentation",
            "visual recognition", "depth estimation", "optical flow", "计算机视觉", "图像分类", "图像分割",
            "目标检测", "语义分割", "深度估计", "光流估计",
        )),
        "language-models": ("Language models", "语言模型", (
            "language modeling", "language modelling", "masked language model",
            "autoregressive language model", "language model evaluation",
            "language model scaling", "next token prediction", "natural language processing",
            "语言建模", "掩码语言模型", "自回归语言模型", "语言模型评测", "自然语言处理",
        )),
        "speech": ("Speech and audio", "语音与音频", (
            "speech recognition", "speech synthesis", "speech enhancement", "text to speech",
            "speech to text", "audio classification", "speaker recognition",
            "audio separation", "语音识别", "语音合成", "语音增强", "音频分类", "说话人识别", "音源分离",
        )),
        "multimodal": ("Multimodal AI", "多模态学习", (
            "multimodal learning", "multimodal models", "multimodal reasoning",
            "multimodal ai", "vision language", "cross modal", "image captioning",
            "visual question answering", "image text alignment", "多模态", "跨模态", "图文对齐", "视觉问答",
            "视觉语言模型",
        )),
        "reinforcement-learning": ("RL and control", "强化学习与控制", (
            "reinforcement learning", "policy gradient", "policy optimization",
            "markov decision process", "q learning", "actor critic", "optimal control",
            "model predictive control", "强化学习", "策略梯度", "马尔可夫决策过程", "最优控制", "模型预测控制",
        )),
        "graph-learning": ("Graph learning", "图学习", (
            "graph learning", "graph neural network", "graph neural networks",
            "graph representation learning", "graph embeddings", "graph convolution",
            "node classification", "graph transformer", "图神经网络", "图表示学习", "图卷积", "图嵌入", "节点分类",
        )),
        "generative-models": ("Generative models", "生成模型", (
            "generative models", "generative modeling", "diffusion model", "diffusion models",
            "latent diffusion", "generative adversarial", "variational autoencoder",
            "flow matching", "生成模型", "扩散模型", "生成对抗网络", "变分自编码器", "流匹配",
        )),
        "interpretability": ("Interpretability", "模型可解释性", (
            "mechanistic interpretability", "model interpretability", "explainable ai",
            "feature attribution", "activation patching", "circuit tracing", "模型可解释性",
            "机制可解释性", "特征归因", "激活修补",
        )),
        "retrieval": ("Retrieval", "搜索与检索", (
            "information retrieval", "retrieval augmented generation", "semantic search",
            "vector search", "dense retrieval", "document retrieval", "passage retrieval",
            "learning to rank", "信息检索", "检索增强生成", "语义搜索", "向量检索", "文档检索", "排序学习",
        )),
        "agents": ("AI agents", "智能体", (
            "ai agent", "ai agents", "llm agent", "llm agents", "multi agent systems",
            "agent planning", "agentic workflows", "tool calling", "tool using agents", "多智能体",
            "智能体规划", "工具调用", "自主智能体",
        )),
        "ai-safety": ("AI safety", "AI 安全", (
            "ai safety", "ai alignment", "model safety", "llm safety", "safety evaluation",
            "alignment evaluation", "模型安全", "模型对齐", "人工智能安全", "人工智能对齐", "ai 安全",
        )),
    },
    "Math": {
        "matrix": ("Algebra", "代数", (
            "matmul", "polynomial flatness", "multiplicative complexity", "乘法复杂度",
            "matrix multiplication", "matrix product", "matrix rank", "tensor rank",
            "bilinear rank", "bilinear complexity", "algebraic complexity",
            "polynomial evaluation", "polynomial approximation", "arithmetic circuits",
            "linear algebra", "abstract algebra", "group theory", "ring theory", "矩阵乘法",
            "矩阵乘积", "矩阵秩", "张量秩", "双线性秩", "代数复杂性", "多项式求值", "多项式逼近", "算术电路", "线性代数", "抽象代数",
        )),
        "puzzles": ("Puzzles", "拼图与最短解", (
            "loopover", "sliding puzzle", "sliding puzzles", "sliding tile puzzle",
            "puzzle distance", "puzzle solving", "rubiks cube", "rubik's cube", "rubik’s cube",
            "rubik cube", "fifteen puzzle", "15 puzzle", "滑块拼图", "数字华容道", "滑块谜题", "拼图最短解",
            "魔方", "华容道",
        )),
        "geometry": ("Geometry", "离散几何", (
            "discrete geometry", "plane geometry", "computational geometry",
            "incidence geometry", "point configurations", "circle packing", "sphere packing",
            "four point circles", "convex hull", "voronoi diagram", "triangle angle",
            "triangles", "circles", "离散几何", "平面几何", "计算几何", "关联几何", "四点圆", "圆堆积", "球堆积",
            "平面点集", "凸包", "三角形内角", "三角形面积", "圆与直线",
        )),
        "topology": ("Topology", "拓扑学", (
            "topology", "topological spaces", "homotopy", "cohomology", "homology groups",
            "fundamental group", "knot theory", "persistent homology", "拓扑学", "代数拓扑", "微分拓扑",
            "拓扑空间", "同伦", "同调群", "上同调", "纽结理论",
        )),
        "number-theory": ("Number theory", "数论", (
            "number theory", "prime numbers", "prime gaps", "prime counting",
            "diophantine equations", "riemann zeta", "modular forms", "数论", "素数间隔", "素数分布",
            "素数计数", "丢番图方程", "黎曼猜想", "模形式",
        )),
        "graph-theory": ("Graph theory", "图论", (
            "graph theory", "graph coloring", "graph colouring", "chromatic number",
            "graph minors", "planar graphs", "hamiltonian cycles", "graph matching", "图论",
            "图着色", "图染色", "平面图", "哈密顿回路", "图匹配",
        )),
        "combinatorics": ("Combinatorics", "组合数学", (
            "combinatorics", "ramsey theory", "ramsey numbers", "extremal set theory",
            "generating functions", "latin squares", "combinatorial designs", "组合数学", "组合计数",
            "拉姆齐理论", "拉姆齐数", "拉丁方", "组合设计",
        )),
        "probability": ("Probability", "概率论", (
            "probability theory", "stochastic processes", "random walks", "random walk",
            "markov chains", "martingales", "brownian motion", "concentration inequalities",
            "概率论", "随机过程", "随机游走", "马尔可夫链", "布朗运动", "集中不等式",
        )),
        "analysis": ("Analysis", "数学分析", (
            "real analysis", "complex analysis", "functional analysis", "harmonic analysis",
            "measure theory", "fourier analysis", "banach spaces", "hilbert spaces", "实分析",
            "复分析", "泛函分析", "调和分析", "测度论", "傅里叶分析", "函数空间",
        )),
        "optimization": ("Optimization", "最优化", (
            "convex optimization", "nonconvex optimization", "constrained optimization",
            "linear programming", "integer programming", "semidefinite programming",
            "optimal transport", "凸优化", "约束优化", "线性规划", "整数规划", "半定规划", "最优传输",
        )),
        "differential-equations": ("ODEs and PDEs", "微分方程", (
            "differential equation", "differential equations", "elliptic pde", "heat equation",
            "wave equation", "navier stokes", "boundary value problem", "微分方程", "热方程", "波动方程",
            "边值问题",
        )),
        "logic": ("Mathematical logic", "数理逻辑", (
            "mathematical logic", "proof theory", "model theory", "set theory",
            "first order logic", "computability theory", "type theory", "数理逻辑", "证明论", "模型论",
            "集合论", "一阶逻辑", "可计算性理论", "类型论",
        )),
        "dynamical-systems": ("Dynamical systems", "动力系统", (
            "dynamical systems", "dynamical system", "ergodic theory", "chaos theory",
            "bifurcation theory", "julia sets", "mandelbrot set", "动力系统", "遍历论", "混沌理论",
            "分岔理论", "朱利亚集", "曼德勃罗集",
        )),
        "differential-geometry": ("Smooth geometry", "微分几何", (
            "differential geometry", "riemannian geometry", "symplectic geometry",
            "smooth manifolds", "riemannian manifolds", "ricci flow", "geodesic curvature",
            "微分几何", "黎曼几何", "辛几何", "光滑流形", "黎曼流形", "里奇流", "测地曲率",
        )),
        "statistics": ("Statistics", "统计学", (
            "statistical inference", "mathematical statistics", "statistical estimation",
            "bayesian inference", "hypothesis testing", "confidence intervals",
            "minimax estimation", "统计推断", "数理统计", "统计估计", "贝叶斯推断", "假设检验", "置信区间",
        )),
        "numerical-analysis": ("Numerical analysis", "数值分析", (
            "numerical analysis", "numerical linear algebra", "numerical integration",
            "floating point error", "roundoff error", "numerical stability",
            "quadrature rules", "数值分析", "数值线性代数", "数值积分", "浮点误差", "舍入误差", "数值稳定性",
        )),
    },
    "Physics": {
        "light": ("Light and shadow", "光与阴影", (
            "black hole shadow", "black hole shadows", "kerr shadow", "photon sphere",
            "photon ring", "gravitational lensing", "strong lensing", "light deflection",
            "黑洞阴影", "黑洞的阴影", "光子球", "光子环", "引力透镜", "光线偏折",
        )),
        "orbits": ("Stable orbits", "稳定轨道", (
            "isco", "innermost stable circular orbit", "stable circular orbits",
            "circular orbit", "circular orbits", "stable orbit", "stable orbits",
            "orbital stability", "circular geodesics", "geodesic stability",
            "orbital precession", "最内稳定圆轨道", "稳定圆轨道", "稳定轨道", "圆形轨道", "轨道稳定性", "圆形测地线", "轨道进动",
        )),
        "quantum-computing": ("Quantum computing", "量子计算", (
            "quantum computing", "quantum computation", "quantum computer",
            "quantum algorithm", "quantum algorithms", "quantum circuit", "quantum circuits",
            "quantum error correction", "quantum gates", "qubits", "量子计算", "量子算法", "量子电路",
            "量子线路", "量子纠错", "量子门", "量子比特",
        )),
        "quantum-mechanics": ("Quantum mechanics", "量子力学", (
            "quantum mechanics", "quantum entanglement", "quantum measurement",
            "quantum tunneling", "quantum tunnelling", "schrodinger equation",
            "schrödinger equation", "量子力学", "量子纠缠", "量子测量", "量子隧穿", "薛定谔方程",
        )),
        "quantum-optics": ("Quantum optics", "量子光学", (
            "quantum optics", "photon statistics", "single photon sources", "cavity qed",
            "photon antibunching", "squeezed light", "量子光学", "光子统计", "单光子源", "光子反聚束", "压缩光",
        )),
        "particle-physics": ("Particle physics", "粒子物理", (
            "particle physics", "high energy physics", "standard model of particle physics",
            "higgs boson", "neutrino oscillations", "particle collider", "quark masses",
            "粒子物理", "高能物理", "希格斯玻色子", "中微子振荡", "粒子对撞机", "夸克质量",
        )),
        "condensed-matter": ("Condensed matter", "凝聚态物理", (
            "condensed matter", "solid state physics", "superconductivity",
            "topological insulators", "quantum hall effect", "band structure", "spin liquids",
            "凝聚态", "固体物理", "超导性", "拓扑绝缘体", "量子霍尔效应", "能带结构", "自旋液体",
        )),
        "statistical-physics": ("Statistical physics", "统计物理", (
            "statistical mechanics", "statistical physics", "ising model",
            "partition function", "renormalization group", "critical exponents", "统计力学",
            "统计物理", "伊辛模型", "配分函数", "重整化群", "临界指数",
        )),
        "thermodynamics": ("Thermodynamics", "热力学", (
            "thermodynamics", "thermodynamic entropy", "carnot cycle", "heat engine",
            "gibbs free energy", "thermal equilibrium", "热力学", "卡诺循环", "热机效率", "吉布斯自由能", "热平衡",
        )),
        "cosmology": ("Cosmology", "宇宙学", (
            "cosmology", "cosmic inflation", "cosmic microwave background", "hubble tension",
            "cosmic expansion", "dark energy", "宇宙学", "宇宙暴胀", "宇宙微波背景", "哈勃张力", "宇宙膨胀", "暗能量",
        )),
        "astrophysics": ("Astrophysics", "天体物理", (
            "astrophysics", "stellar evolution", "neutron stars", "stellar structure",
            "accretion disks", "supernovae", "galaxy formation", "天体物理", "恒星演化", "中子星", "恒星结构",
            "吸积盘", "超新星", "星系形成",
        )),
        "gravitational-waves": ("Gravitational waves", "引力波", (
            "gravitational waves", "gravitational wave", "gravitational radiation",
            "binary inspiral", "black hole ringdown", "引力波", "引力辐射", "黑洞振铃",
        )),
        "electromagnetism": ("EM fields", "电磁学", (
            "electromagnetism", "maxwell equations", "maxwell's equations",
            "maxwell’s equations", "electromagnetic waves", "electrostatics", "magnetostatics",
            "电磁学", "麦克斯韦方程", "电磁波", "静电学", "静磁学",
        )),
        "fluid-dynamics": ("Fluid dynamics", "流体力学", (
            "fluid dynamics", "fluid mechanics", "navier stokes", "turbulent flow",
            "incompressible flow", "vortex dynamics", "流体力学", "湍流", "不可压缩流", "涡旋动力学", "纳维斯托克斯",
        )),
        "plasma-physics": ("Plasma physics", "等离子体物理", (
            "plasma physics", "plasma waves", "magnetohydrodynamics", "tokamak",
            "magnetic confinement", "等离子体物理", "等离子体波", "磁流体力学", "托卡马克", "磁约束聚变",
        )),
        "nuclear-physics": ("Nuclear physics", "核物理", (
            "nuclear physics", "nuclear structure", "nuclear reactions", "nuclear decay",
            "nuclear binding energy", "核物理", "原子核结构", "核反应", "核衰变", "核结合能",
        )),
    },
}
