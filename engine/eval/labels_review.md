# Relevance labels: review

Each table is the union of the top 10 results of TF-IDF, BM25 and BM25 + PageRank for one query.
Change the number in the **Label** column where you disagree: 2 = the article is about the topic,
1 = it covers the topic substantially, 0 = not relevant. **Ranks** shows the position under TF-IDF / BM25 /
BM25 + PageRank (– = not in that top 10). Labels are read back with `python -m minisearch.evaluate --apply`.

## 1. shortest path algorithm

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 2 | [Hub labels](https://en.wikipedia.org/wiki/Hub_labels) | … fast for finding the shortest paths between nodes in a graph, which may represent, for example, road networks. This method allows … | 1 / – / – |
| 2 | [Yen's algorithm](https://en.wikipedia.org/wiki/Yen%27s_algorithm) | In graph theory, Yen's algorithm computes single-source K -shortest loopless paths for a graph with non-negative edge cost. The algorithm … | 2 / 2 / 8 |
| 2 | [Seidel's algorithm](https://en.wikipedia.org/wiki/Seidel%27s_algorithm) | Seidel's algorithm is an algorithm designed by Raimund Seidel in 1992 for the all-pairs-shortest-path problem for undirected, unweighted, … | 3 / – / – |
| 2 | [Johnson's algorithm](https://en.wikipedia.org/wiki/Johnson%27s_algorithm) | Johnson's algorithm is a way to find the shortest paths between all pairs of vertices in an edge-weighted directed graph. It allows some of … | 4 / 4 / 5 |
| 2 | [k shortest path routing](https://en.wikipedia.org/wiki/K_shortest_path_routing) | … problem is the loopless k shortest paths. Finding k shortest paths is possible by extending Dijkstra's algorithm or the Bellman-Ford … | 5 / 1 / 4 |
| 0 | [Addition-chain exponentiation](https://en.wikipedia.org/wiki/Addition-chain_exponentiation) | … constructed by a variety of algorithms (since a shortest addition chain is very difficult to find). The shortest addition-chain algorithm … | 6 / – / – |
| 2 | [Suurballe's algorithm](https://en.wikipedia.org/wiki/Suurballe%27s_algorithm) | … case of a minimum cost flow algorithm that repeatedly pushes the maximum possible amount of flow along a shortest augmenting path. The … | 7 / 3 / 10 |
| 1 | [Brandes' algorithm](https://en.wikipedia.org/wiki/Brandes%27_algorithm) | … is the total number of shortest paths from node to node, and is the number of these paths which pass through. For an unweighted … | 8 / 8 / – |
| 0 | [Hierarchical closeness](https://en.wikipedia.org/wiki/Hierarchical_closeness) | … the most nodes by the shortest paths. The hierarchical closeness explicitly includes information about the range of other nodes … | 9 / – / – |
| 0 | [Edmonds–Karp algorithm](https://en.wikipedia.org/wiki/Edmonds%E2%80%93Karp_algorithm) | … Another property of this algorithm is that the length of the shortest augmenting path increases monotonically. A proof outline using … | 10 / – / 7 |
| 2 | [Dijkstra's algorithm](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm) | Dijkstra's algorithm (/ ˈ d aɪ k. s t r ə z /, DYKE -strəz) is an algorithm for finding the shortest paths between nodes in a weighted … | – / 5 / 1 |
| 2 | [Floyd–Warshall algorithm](https://en.wikipedia.org/wiki/Floyd%E2%80%93Warshall_algorithm) | … algorithm, the Roy–Warshall algorithm, the Roy–Floyd algorithm, or the WFI algorithm) is an algorithm for finding shortest paths in a … | – / 6 / 2 |
| 2 | [Parallel single-source shortest path algorithm](https://en.wikipedia.org/wiki/Parallel_single-source_shortest_path_algorithm) | A central problem in algorithmic graph theory is the shortest path problem. One of the generalizations of the shortest path problem is … | – / 7 / – |
| 1 | [Auction algorithm](https://en.wikipedia.org/wiki/Auction_algorithm) | … variation of the auction algorithm that solves shortest path problems was introduced by Bertsekas in 1991. It is a simple algorithm … | – / 9 / – |
| 2 | [Bellman–Ford algorithm](https://en.wikipedia.org/wiki/Bellman%E2%80%93Ford_algorithm) | The Bellman–Ford algorithm is an algorithm that computes shortest paths from a single source vertex to all of the other vertices in a … | – / 10 / 3 |
| 2 | [A* search algorithm](https://en.wikipedia.org/wiki/A*_search_algorithm) | … node and a goal node, the algorithm finds the shortest path (with respect to the given weights) from source to goal. One major … | – / – / 6 |
| 1 | [Pathfinding](https://en.wikipedia.org/wiki/Pathfinding) | … based heavily on Dijkstra's algorithm for finding the shortest path on a weighted graph. Pathfinding is closely related to the shortest … | – / – / 9 |

## 2. balanced binary search tree

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 1 | [Search tree](https://en.wikipedia.org/wiki/Search_tree) | … the right. The advantage of search trees is their efficient search time given the tree is reasonably balanced, which is to say the leaves … | 1 / 4 / 2 |
| 1 | [Order statistic tree](https://en.wikipedia.org/wiki/Order_statistic_tree) | … science, an order statistic tree is a variant of the binary search tree (or more generally, a B-tree) that supports two additional … | 2 / – / – |
| 0 | [Multiplicative binary search](https://en.wikipedia.org/wiki/Multiplicative_binary_search) | … of the corresponding balanced binary search tree. This places the first pivot of a binary search as the first element in the … | 3 / – / – |
| 0 | [Y-fast trie](https://en.wikipedia.org/wiki/Y-fast_trie) | … and for each group a balanced binary search tree is created. To facilitate efficient insertion and deletion, each group contains … | 4 / 1 / 4 |
| 0 | [Sorted array](https://en.wikipedia.org/wiki/Sorted_array) | … is the same as for self-balancing binary search trees. In some data structures, an array of structures is used. In such cases, the … | 5 / – / 7 |
| 1 | [Right rotation](https://en.wikipedia.org/wiki/Right_rotation) | … bit) becoming the leftmost. Tree rotation In a binary search tree, a right rotation is the movement of a node, X, down to the right. This … | 6 / – / – |
| 1 | [Left rotation](https://en.wikipedia.org/wiki/Left_rotation) | … becoming the rightmost. Tree rotation In a binary search tree, a left rotation is the movement of a node, X, down to the left. This … | 7 / – / – |
| 1 | [Tree sort](https://en.wikipedia.org/wiki/Tree_sort) | … case complexity when a self-balancing tree is used, but even more overhead. Efficiency Adding one item to a binary search tree is on … | 8 / 9 / – |
| 1 | [Range tree](https://en.wikipedia.org/wiki/Range_tree) | … structure A range tree on a set of 1-dimensional points is a balanced binary search tree on those points. The points stored in … | 9 / 6 / – |
| 2 | [Self-balancing binary search tree](https://en.wikipedia.org/wiki/Self-balancing_binary_search_tree) | In computer science, a self-balancing binary search tree (BST) is any node -based binary search tree that automatically keeps its height … | 10 / 2 / 1 |
| 2 | [Scapegoat tree](https://en.wikipedia.org/wiki/Scapegoat_tree) | … science, a scapegoat tree is a self-balancing binary search tree, invented by Arne Andersson in 1989 and rediscovered by Igal … | – / 3 / 5 |
| 2 | [AVL tree](https://en.wikipedia.org/wiki/AVL_tree) | In computer science, an AVL tree (named after inventors A delson- V elsky and L andis) is a self-balancing binary search tree. In an AVL … | – / 5 / 3 |
| 2 | [Day–Stout–Warren algorithm](https://en.wikipedia.org/wiki/Day%E2%80%93Stout%E2%80%93Warren_algorithm) | … is a method for efficiently balancing binary search trees – that is, decreasing their height to O (log n) nodes, where n is the total … | – / 7 / – |
| 0 | [List-labeling problem](https://en.wikipedia.org/wiki/List-labeling_problem) | … labeling can be solved via balanced binary search trees. Consider, a binary search tree on S of height. We can label every node in the … | – / 8 / – |
| 0 | [k -d tree](https://en.wikipedia.org/wiki/K-d_tree) | … search key (e.g. range searches and nearest neighbor searches) & Creating point clouds. k -d trees are a special case of binary … | – / 10 / 6 |
| 1 | [B-tree](https://en.wikipedia.org/wiki/B-tree) | … one node than a regular self-balancing binary search tree, the B-tree reduces the height of the tree and puts the data in fewer separate … | – / – / 8 |
| 0 | [Binary search](https://en.wikipedia.org/wiki/Binary_search) | … queries. However, binary search is usually more efficient for searching as binary search trees will most likely be imperfectly … | – / – / 9 |
| 2 | [Splay tree](https://en.wikipedia.org/wiki/Splay_tree) | … to access again. Like self-balancing binary search trees, a splay tree performs basic operations such as insertion, look-up and removal … | – / – / 10 |

## 3. hash table collision resolution

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 2 | [Double hashing](https://en.wikipedia.org/wiki/Double_hashing) | … with open addressing in hash tables to resolve hash collisions, by using a secondary hash of the key as an offset when a collision … | 1 / 2 / 3 |
| 1 | [k -independent hashing](https://en.wikipedia.org/wiki/K-independent_hashing) | … applying simple tabulation hashing iteratively. Independence needed by different types of collision resolution The notion of ⁠ ⁠ … | 2 / 4 / 6 |
| 2 | [Dynamic perfect hashing](https://en.wikipedia.org/wiki/Dynamic_perfect_hashing) | … science, dynamic perfect hashing is a programming technique for resolving collisions in a hash table data structure. While more … | 3 / 9 / 9 |
| 1 | [Universal hashing](https://en.wikipedia.org/wiki/Universal_hashing) | … until then, the same hash function continues to be used over and over. (Some collision resolution schemes, such as dynamic perfect … | 4 / 5 / 5 |
| 0 | [Pearson hashing](https://en.wikipedia.org/wiki/Pearson_hashing) | … plus a 256-byte lookup table containing a permutation of the values 0 through 255. This hash function is a CBC-MAC that uses an … | 5 / – / – |
| 1 | [Perfect hash function](https://en.wikipedia.org/wiki/Perfect_hash_function) | … hash function can, as any hash function, be used to implement hash tables, with the advantage that no collision resolution has to be … | 6 / 8 / 8 |
| 0 | [Collision problem](https://en.wikipedia.org/wiki/Collision_problem) | The r-to-1 collision problem is an important theoretical problem in complexity theory, quantum computing, and computational mathematics. … | 7 / – / – |
| 2 | [Cuckoo hashing](https://en.wikipedia.org/wiki/Cuckoo_hashing) | … programming for resolving hash collisions of values of hash functions in a table, with worst-case constant lookup time. The name … | 8 / 6 / 7 |
| 2 | [Linear probing](https://en.wikipedia.org/wiki/Linear_probing) | … programming for resolving collisions in hash tables, data structures for maintaining a collection of key–value pairs and looking up the … | 9 / 3 / 4 |
| 2 | [Hash table](https://en.wikipedia.org/wiki/Hash_table) | … lookup of a specific key. Collision resolution through chaining with linked lists is a common method of implementation of hash tables. … | 10 / 1 / 1 |
| 1 | [Hash function](https://en.wikipedia.org/wiki/Hash_function) | … the item is added to the table there. If the hash code indexes a full slot, then some kind of collision resolution is required: the … | – / 7 / 2 |
| 0 | [Rainbow table](https://en.wikipedia.org/wiki/Rainbow_table) | … of plaintexts. Rainbow tables Rainbow tables effectively solve the problem of collisions with ordinary hash chains by replacing the … | – / 10 / – |
| 0 | [Data structure](https://en.wikipedia.org/wiki/Data_structure) | … access in the average case. Hash tables are commonly used in dictionaries, caches, and database indexing. However, hash collisions can … | – / – / 10 |

## 4. garbage collection

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 1 | [Write barrier](https://en.wikipedia.org/wiki/Write_barrier) | … in the correct order. In garbage collection A write barrier in a garbage collector is a fragment of code emitted by the compiler … | 1 / 6 / – |
| 2 | [Concurrent mark sweep collector](https://en.wikipedia.org/wiki/Concurrent_mark_sweep_collector) | … or CMS) was a mark-and-sweep garbage collector in the Oracle HotSpot Java virtual machine (JVM) available since version 1.4.1. It was … | 2 / – / – |
| 2 | [Garbage-first collector](https://en.wikipedia.org/wiki/Garbage-first_collector) | Garbage-First (G1) is a garbage collection algorithm introduced in the Oracle HotSpot Java virtual machine (JVM) 6 Update 14 and supported … | 3 / 2 / 1 |
| 1 | [Ephemeron](https://en.wikipedia.org/wiki/Ephemeron) | … two related problems in garbage collected systems. On the one hand, an ephemeron provides a notification when some object is about to … | 4 / 1 / 2 |
| 2 | [Mark–compact algorithm](https://en.wikipedia.org/wiki/Mark%E2%80%93compact_algorithm) | … algorithm is a type of garbage collection algorithm used to reclaim unreachable memory. Mark–compact algorithms can be regarded as a … | 5 / 4 / 6 |
| 0 | [Pony (programming language)](https://en.wikipedia.org/wiki/Pony_(programming_language)) | … by reference between actors. Garbage collection is performed concurrently, per-actor, which eliminates the need to pause program execution … | 6 / 5 / 10 |
| 0 | [Singularity (operating system)](https://en.wikipedia.org/wiki/Singularity_(operating_system)) | … memory management and garbage collection, threading, and marshalling data to and from native code, as well as verification of CIL … | 7 / 7 / 7 |
| 0 | [Qore (programming language)](https://en.wikipedia.org/wiki/Qore_(programming_language)) | … high-level, general-purpose, garbage collected dynamic programming language, featuring support for code embedding and sandboxing with … | 8 / 3 / 5 |
| 0 | [Cecil (programming language)](https://en.wikipedia.org/wiki/Cecil_(programming_language)) | … (generics, polymorphism), garbage collection, and delegation are also supported. Cecil also supports a module mechanism for isolating … | 9 / 10 / – |
| 0 | [Language interoperability](https://en.wikipedia.org/wiki/Language_interoperability) | … with a Java style garbage collector by changing de-allocation behavior to delete the object, but not reclaim the memory. This … | 10 / – / – |
| 0 | [Outline of the C sharp programming language](https://en.wikipedia.org/wiki/Outline_of_the_C_sharp_programming_language) | … memory management via garbage collection Object-oriented programming language History of C# Anders Hejlsberg – lead architect and … | – / 8 / – |
| 0 | [Java (programming language)](https://en.wikipedia.org/wiki/Java_(programming_language)) | … add overhead and complexity. Garbage collection does not prevent logical memory leaks, i.e. those where the memory is still referenced but … | – / 9 / 3 |
| 1 | [Memory management](https://en.wikipedia.org/wiki/Memory_management) | … by available memory. Garbage collection Garbage collection is a strategy for automatically detecting memory allocated to objects … | – / – / 4 |
| 0 | [D (programming language)](https://en.wikipedia.org/wiki/D_(programming_language)) | … and supports both automatic (garbage collected) and manual memory management. D programs are structured as modules that can be compiled … | – / – / 8 |
| 0 | [Limbo (programming language)](https://en.wikipedia.org/wiki/Limbo_(programming_language)) | … typed channels automatic garbage collection simple abstract data types Virtual machine The Dis virtual machine that executes Limbo … | – / – / 9 |

## 5. public key encryption

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 1 | [Cryptosystem](https://en.wikipedia.org/wiki/Cryptosystem) | … in order to distinguish an encryption scheme as being either a symmetric-key or public-key type of cryptosystem. For example, in … | 1 / 2 / 3 |
| 1 | [Key transparency](https://en.wikipedia.org/wiki/Key_transparency) | Key transparency allows communicating parties to verify public keys used in end-to-end encryption. In many end-to-end encryption services, … | 2 / 7 / – |
| 0 | [MIME Object Security Services](https://en.wikipedia.org/wiki/MIME_Object_Security_Services) | … layer. Asymmetric (public key) cryptography is used in support of the digital signature service and encryption key management. … | 3 / 9 / – |
| 0 | [Link encryption](https://en.wikipedia.org/wiki/Link_encryption) | Link encryption is an approach to communications security that encrypts and decrypts all network traffic at each network routing point … | 4 / – / – |
| 0 | [Array controller based encryption](https://en.wikipedia.org/wiki/Array_controller_based_encryption) | … diagram above. Each point of encryption has different merits and costs. Within the diagram, the key server components are also shown for … | 5 / – / – |
| 1 | [List of cryptosystems](https://en.wikipedia.org/wiki/List_of_cryptosystems) | … Encryption Standard, also known as AES and Rijndael. Public-key cryptosystems Public-key cryptosystems use a … | 6 / 5 / – |
| 0 | [Master/Session](https://en.wikipedia.org/wiki/Master/Session) | … Master/Session is a key management scheme in which a pre-shared Key Encrypting Key (called the "Master" key) is used to encrypt a … | 7 / – / – |
| 0 | [Hyper-encryption](https://en.wikipedia.org/wiki/Hyper-encryption) | Hyper-encryption is a form of encryption invented by Michael O. Rabin which uses a high-bandwidth source of public random bits, together … | 8 / – / – |
| 0 | [Dynamic encryption](https://en.wikipedia.org/wiki/Dynamic_encryption) | … relies on the frequency of key changes and the key agreement scheme. Dynamic Encryption enhances such a system by defining a set of … | 9 / – / – |
| 0 | [Protocol composition logic](https://en.wikipedia.org/wiki/Protocol_composition_logic) | … protocols that use symmetric-key and public-key cryptography. PCL is designed around a process calculus with actions for various possible … | 10 / – / – |
| 2 | [Hybrid cryptosystem](https://en.wikipedia.org/wiki/Hybrid_cryptosystem) | … than comparable symmetric-key cryptosystems. In many applications, the high cost of encrypting long messages in a public-key … | – / 1 / 6 |
| 1 | [Malleability (cryptography)](https://en.wikipedia.org/wiki/Malleability_(cryptography)) | … adversary can construct an encryption of for any, as. In the RSA cryptosystem, a plaintext is encrypted as, where is the public key. … | – / 3 / – |
| 0 | [Forward anonymity](https://en.wikipedia.org/wiki/Forward_anonymity) | … uses forward anonymity is a public key cryptography system, where the public key is well-known and used to encrypt a message, and an … | – / 4 / – |
| 1 | [Encryption](https://en.wikipedia.org/wiki/Encryption) | … of modern computing. Modern encryption schemes use the concepts of public-key and symmetric-key. History Ancient One of the earliest … | – / 6 / 2 |
| 0 | [PURB (cryptography)](https://en.wikipedia.org/wiki/PURB_(cryptography)) | … of recipients the data is encrypted for, the identities or public keys of the recipients, and the ciphers or suites that were used to … | – / 8 / – |
| 1 | [Cryptography](https://en.wikipedia.org/wiki/Cryptography) | … Asymmetric systems use a "public key" to encrypt a message and a related "private key" to decrypt it. The advantage of asymmetric … | – / 10 / 1 |
| 1 | [Key (cryptography)](https://en.wikipedia.org/wiki/Key_(cryptography)) | … cryptography has separate keys for encrypting and decrypting. These keys are known as the public and private keys, … | – / – / 4 |
| 0 | [Ciphertext](https://en.wikipedia.org/wiki/Ciphertext) | … categories: Private-key cryptography (symmetric key algorithm): one shared key is used for encryption and decryption Public-key … | – / – / 5 |
| 0 | [Cipher](https://en.wikipedia.org/wiki/Cipher) | … where one same key is used for encryption and decryption, and asymmetric key algorithms (Public-key cryptography), where two … | – / – / 7 |
| 1 | [S/MIME](https://en.wikipedia.org/wiki/S/MIME) | … is a standard for public-key encryption and signing of MIME data. S/MIME is on an IETF standards track and defined in a number … | – / – / 8 |
| 1 | [Post-quantum cryptography](https://en.wikipedia.org/wiki/Post-quantum_cryptography) | … has recommended the McEliece public key encryption system as a candidate for long term protection against attacks by quantum computers. In … | – / – / 9 |
| 0 | [Symmetric-key algorithm](https://en.wikipedia.org/wiki/Symmetric-key_algorithm) | … main drawbacks of symmetric -key encryption, in comparison to asymmetric-key encryption (also known as public-key encryption). However, … | – / – / 10 |

## 6. sql query optimization

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 0 | [Result set](https://en.wikipedia.org/wiki/Result_set) | … set of results returned by a query, usually in the same format as the database the query is called on. For example, in SQL, which is used … | 1 / – / – |
| 0 | [SQL:2008](https://en.wikipedia.org/wiki/SQL:2008) | SQL:2008 is the sixth revision of the ISO and ANSI standard for the SQL database query language. It was formally adopted in July 2008. The … | 2 / – / – |
| 0 | [SQL:2003](https://en.wikipedia.org/wiki/SQL:2003) | SQL:2003 is the fifth revision of the SQL database query language. The standard consists of 9 parts which are described in detail in SQL. … | 3 / – / – |
| 0 | [SQL:2016](https://en.wikipedia.org/wiki/SQL:2016) | … – Database languages – SQL") is the eighth revision of the ISO (1987) and ANSI (1986) standard for the SQL database query language. … | 4 / – / – |
| 0 | [.QL](https://en.wikipedia.org/wiki/.QL) | … reminiscent of the standard query language SQL and the object-oriented programming language Java..QL is an object-oriented variant of a … | 5 / – / – |
| 0 | [Module SQL](https://en.wikipedia.org/wiki/Module_SQL) | … chapter 13) defines an SQL module as an SQL client module, and the language in which SQL queries are called is referred to as the … | 6 / – / – |
| 0 | [SQL-92](https://en.wikipedia.org/wiki/SQL-92) | SQL-92 (also called SQL 2) was the third revision of the SQL database query language. Unlike SQL-89, it was a major revision of the … | 7 / – / – |
| 0 | [SQL:1999](https://en.wikipedia.org/wiki/SQL:1999) | SQL:1999 (also called SQL 3) was the fourth revision of the SQL database query language. It introduced many new features, many of which … | 8 / – / 10 |
| 0 | [SQL:2023](https://en.wikipedia.org/wiki/SQL:2023) | … – Database languages – SQL") is the ninth edition of the ISO (1987) and ANSI (1986) standard for the SQL database query language. It … | 9 / 8 / 8 |
| 0 | [Hekaton (database)](https://en.wikipedia.org/wiki/Hekaton_(database)) | … storage. Hekaton is instead optimized for a working set stored entirely in main memory, but is still accessible via T-SQL like normal … | 10 / – / – |
| 2 | [Query optimization](https://en.wikipedia.org/wiki/Query_optimization) | … on the complexity of the SQL query. There are two types of optimization. These consist of logical optimization—which generates a … | – / 1 / 1 |
| 1 | [Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) | … confused with parameterized query) is a feature where the database pre-compiles SQL code and stores the results, separating it from data. … | – / 2 / 7 |
| 0 | [DUAL table](https://en.wikipedia.org/wiki/DUAL_table) | … USER. Example use Oracle's SQL syntax requires the FROM clause but some queries don't require any tables - DUAL can be used in these … | – / 3 / 9 |
| 1 | [Materialized view](https://en.wikipedia.org/wiki/Materialized_view) | … limits the types of possible queries to do this. This mechanism has been realised since the 2000 version of SQL Server. Example syntax to … | – / 4 / 4 |
| 0 | [SQL syntax](https://en.wikipedia.org/wiki/SQL_syntax) | … or to change program flow. Queries, which retrieve the data based on specific criteria. This is an important element of SQL. Statements, … | – / 5 / – |
| 0 | [Microsoft Access](https://en.wikipedia.org/wiki/Microsoft_Access) | … of Fox's Rushmore query optimization routines into Access, Microsoft Access quickly became the dominant database for … | – / 6 / 5 |
| 0 | [User-defined function](https://en.wikipedia.org/wiki/User-defined_function) | … has an influence on the query optimizer when compiling a SQL statement. SQL-data access - tells the database management system … | – / 7 / 6 |
| 0 | [SQL](https://en.wikipedia.org/wiki/SQL) | Structured Query Language (SQL) (pronounced / ˌ ɛ s ˌ k j u ˈ ɛ l / S-Q-L; or alternatively as / ˈ s iː k w ə l / "sequel") is a … | – / 9 / 3 |
| 0 | [Database](https://en.wikipedia.org/wiki/Database) | … and the vast majority use SQL for writing and querying data. In the 2000s, non-relational databases became popular, collectively … | – / 10 / 2 |

## 7. neural network training

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 0 | [Eager learning](https://en.wikipedia.org/wiki/Eager_learning) | … such as an artificial neural network, is that the target function will be approximated globally during training, thus requiring … | 1 / – / – |
| 0 | [Neural computation](https://en.wikipedia.org/wiki/Neural_computation) | Neural computation is the information processing performed by networks of neurons. Neural computation is affiliated with the philosophical … | 2 / – / – |
| 0 | [Intelligent control](https://en.wikipedia.org/wiki/Intelligent_control) | … computing approaches like neural networks, Bayesian probability, fuzzy logic, machine learning, reinforcement learning, evolutionary … | 3 / – / – |
| 2 | [Almeida–Pineda recurrent backpropagation](https://en.wikipedia.org/wiki/Almeida%E2%80%93Pineda_recurrent_backpropagation) | … is applicable to recurrent neural networks. It is a type of supervised learning. It was described somewhat cryptically in Richard … | 4 / – / – |
| 1 | [Lottery ticket hypothesis](https://en.wikipedia.org/wiki/Lottery_ticket_hypothesis) | … the core backbone of the network shows up. Origin Lottery Ticket Hypothesis uses a concept from 1990 from training neural … | 5 / 1 / 5 |
| 1 | [Grokking (machine learning)](https://en.wikipedia.org/wiki/Grokking_(machine_learning)) | … that grokking occurs when neural networks transition from a "lazy training" regime where the weights do not deviate far from … | 6 / – / – |
| 0 | [Hidden layer](https://en.wikipedia.org/wiki/Hidden_layer) | In artificial neural networks, a hidden layer is a layer of artificial neurons that is neither an input layer nor an output layer. The … | 7 / – / – |
| 2 | [Curriculum learning](https://en.wikipedia.org/wiki/Curriculum_learning) | … roots in the early study of neural networks such as Jeffrey Elman 's 1993 paper Learning and development in neural networks: the … | 8 / – / – |
| 1 | [Highway network](https://en.wikipedia.org/wiki/Highway_network) | … the state of the art was training deep neural networks with 20 to 30 layers. Stacking too many layers led to a steep reduction in … | 9 / 4 / – |
| 0 | [Connectionist expert system](https://en.wikipedia.org/wiki/Connectionist_expert_system) | … systems are artificial neural network (ANN) based expert systems where the ANN generates inferencing rules e.g., fuzzy-multi layer … | 10 / – / – |
| 2 | [Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_(machine_learning)) | … two hidden layers. Deep neural networks are capable of learning sophisticated hierarchical representations. Training neural networks … | – / 2 / 1 |
| 1 | [Types of artificial neural networks](https://en.wikipedia.org/wiki/Types_of_artificial_neural_networks) | … connection weights were trained with back propagation (supervised learning). Convolutional A convolutional neural network (CNN, or … | – / 3 / – |
| 1 | [History of artificial neural networks](https://en.wikipedia.org/wiki/History_of_artificial_neural_networks) | … data handling, a method to train arbitrarily deep neural networks, was published by Alexey Ivakhnenko and Valentin Lapa in 1965; they … | – / 5 / – |
| 0 | [Spiking neural network](https://en.wikipedia.org/wiki/Spiking_neural_network) | … information as pulse trains so as not to lose information. This avoids the complexity of a recurrent neural network (RNN). Impulse … | – / 6 / – |
| 0 | [Deep backward stochastic differential equation method](https://en.wikipedia.org/wiki/Deep_backward_stochastic_differential_equation_method) | … algorithm made the training of multilayer neural networks possible. In 2006, the Deep Belief Networks proposed by Geoffrey … | – / 7 / – |
| 0 | [You Only Look Once](https://en.wikipedia.org/wiki/You_Only_Look_Once) | … architecture is as follows: Train a neural network for image classification only ("classification-trained network"). This could be one … | – / 8 / – |
| 1 | [Neural scaling law](https://en.wikipedia.org/wiki/Neural_scaling_law) | … as GPUs or TPUs. The cost of training a neural network model is a function of several factors, including model size, training dataset … | – / 9 / – |
| 0 | [Machine learning in video games](https://en.wikipedia.org/wiki/Machine_learning_in_video_games) | … require powerful machines to train and run on. Convolutional neural networks Convolutional neural networks (CNN) are specialized ANNs … | – / 10 / – |
| 1 | [Machine learning](https://en.wikipedia.org/wiki/Machine_learning) | … more efficient methods for training deep neural networks (a particular narrow subdomain of machine learning) that contain many layers of … | – / – / 2 |
| 1 | [Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) | … the network and allowing the training of larger, more powerful networks. Despite its design, most convolutional neural networks are not … | – / – / 3 |
| 2 | [Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) | … method commonly used for training a neural network in computing parameter updates. It is an efficient application of the chain rule to … | – / – / 4 |
| 0 | [DeepDream](https://en.wikipedia.org/wiki/DeepDream) | … layers of the visual cortex. Neural networks are trained on input vectors and are altered by internal variations during the training … | – / – / 6 |
| 0 | [Seq2seq](https://en.wikipedia.org/wiki/Seq2seq) | … alignment model is another neural network model that is trained jointly with the seq2seq model used to calculate how well an input, … | – / – / 7 |
| 0 | [Large language model](https://en.wikipedia.org/wiki/Large_language_model) | … learning model —typically a neural network —trained on a vast amount of text for natural language processing tasks, especially language … | – / – / 8 |
| 0 | [Artificial intelligence](https://en.wikipedia.org/wiki/Artificial_intelligence) | … descent are commonly used to train neural networks, through the backpropagation algorithm. Another type of local search is evolutionary … | – / – / 9 |
| 0 | [Neural style transfer](https://en.wikipedia.org/wiki/Neural_style_transfer) | … by their use of deep neural networks for the sake of image transformation. Common uses for NST are the creation of artificial … | – / – / 10 |

## 8. tcp congestion control

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 2 | [DECbit](https://en.wikipedia.org/wiki/DECbit) | DECbit is a TCP congestion control technique implemented in routers to avoid congestion. Its utility is to predict possible congestion and … | 1 / 1 / 1 |
| 1 | [Rate Based Satellite Control Protocol](https://en.wikipedia.org/wiki/Rate_Based_Satellite_Control_Protocol) | … Rate Based Satellite Control Protocol (RBSCP) is a tunneling method proposed by Cisco to improve the performance of satellite … | 2 / 3 / 5 |
| 0 | [Lightweight Presentation Protocol](https://en.wikipedia.org/wiki/Lightweight_Presentation_Protocol) | … services on top of TCP/IP based protocol stacks. It is defined in RFC 1085. The Lightweight Presentation Protocol describes an … | 3 / – / – |
| 1 | [Nagle's algorithm](https://en.wikipedia.org/wiki/Nagle%27s_algorithm) | … Comments (RFC) with title Congestion Control in IP/TCP Internetworks in RFC 896. The RFC describes what Nagle calls the "small-packet … | 4 / 2 / 3 |
| 1 | [Fairness measure](https://en.wikipedia.org/wiki/Fairness_measure) | … of fairness. Transmission Control Protocol fairness Congestion control mechanisms for new network transmission protocols or … | 5 / 5 / 4 |
| 0 | [TCP/IP stack fingerprinting](https://en.wikipedia.org/wiki/TCP/IP_stack_fingerprinting) | TCP/IP stack fingerprinting is the remote detection of the characteristics of a TCP/IP stack implementation. The combination of parameters … | 6 / – / – |
| 0 | [Hierarchical routing](https://en.wikipedia.org/wiki/Hierarchical_routing) | … Transmission Control Protocol / Internet Protocol (TCP/IP) routing is based on a two-level hierarchical routing in which … | 7 / 6 / 6 |
| 1 | [Karn's algorithm](https://en.wikipedia.org/wiki/Karn%27s_algorithm) | … when using the Transmission Control Protocol (TCP) in computer networking. The algorithm, also sometimes termed as the Karn-Partridge … | 8 / – / – |
| 1 | [QUIC](https://en.wikipedia.org/wiki/QUIC) | … (FEC) and improved congestion control. One concern about the move from TCP to UDP is that TCP is widely adopted and many of the … | 9 / 4 / 2 |
| 0 | [Load-balanced switch](https://en.wikipedia.org/wiki/Load-balanced_switch) | … undesirable because TCP does not perform well with reordered packets. By adding yet more latency and buffering, the load-balanced … | 10 / 10 / – |
| 0 | [Connection-oriented communication](https://en.wikipedia.org/wiki/Connection-oriented_communication) | … such as the Transmission Control Protocol (TCP) protocol, allowing data to be delivered in order. Although the lower-layer switching … | – / 7 / 8 |
| 0 | [NPL network](https://en.wikipedia.org/wiki/NPL_network) | … an adaptive method of congestion control that he called isarithmic. Internetworking The NPL network was a testbed for … | – / 8 / 9 |
| 0 | [Packet switching](https://en.wikipedia.org/wiki/Packet_switching) | … software design, and network control. The UCLA NMC and the BBN team also investigated network congestion. The Network Working Group, led … | – / 9 / 7 |
| 0 | [Ski rental problem](https://en.wikipedia.org/wiki/Ski_rental_problem) | … much can interfere with the TCP's congestion control mechanisms, and thus we should not allow the latency between a packet's arrival time … | – / – / 10 |

## 9. virtual memory paging

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 1 | [Address space](https://en.wikipedia.org/wiki/Address_space) | … iconic example of virtual-to-physical address translation is virtual memory, where different pages of virtual address space map … | 1 / 3 / 1 |
| 0 | [Shadow paging](https://en.wikipedia.org/wiki/Shadow_paging) | In computer science, shadow paging is a technique for providing atomicity and durability (two of the ACID properties) in database systems. … | 2 / – / – |
| 0 | [K-D-B-tree](https://en.wikipedia.org/wiki/K-D-B-tree) | … is to optimize external memory accesses like those from a hard-disk, a page is considered to have overflowed or be overfilled if the … | 3 / – / – |
| 2 | [Memory management (operating systems)](https://en.wikipedia.org/wiki/Memory_management_(operating_systems)) | … the computer's primary memory into fixed-size units called page frames, and the program's virtual address space into pages of the … | 4 / 1 / 2 |
| 0 | [Load–store unit](https://en.wikipedia.org/wiki/Load%E2%80%93store_unit) | … instructions, generating virtual addresses of load and store operations and loading data from memory or storing it back to memory from … | 5 / – / – |
| 1 | [LIRS caching algorithm](https://en.wikipedia.org/wiki/LIRS_caching_algorithm) | … a Content Repository. An in-memory LIRS cache is developed in the Red Hat JBoss Data Virtualization System. LIRS is used in the H2 … | 6 / – / – |
| 0 | [Slab allocation](https://en.wikipedia.org/wiki/Slab_allocation) | … is a contiguous piece of memory, usually made of several virtually contiguous pages. The slab is the actual container of data … | 7 / 4 / 10 |
| 0 | [CPU modes](https://en.wikipedia.org/wiki/CPU_modes) | … of the CPU, but additional virtual-memory registers, page-table entries, and other data may track mode identifiers for other resources. … | 8 / 5 / – |
| 0 | [Ping-pong scheme](https://en.wikipedia.org/wiki/Ping-pong_scheme) | … multiple writes to the same page of that file can produce a slim chance of data loss. Assuming for simplicity that the log file is … | 9 / – / – |
| 2 | [Page replacement algorithm](https://en.wikipedia.org/wiki/Page_replacement_algorithm) | … operating system that uses paging for virtual memory management, page replacement algorithms decide which memory pages to page out, … | 10 / 2 / 3 |
| 0 | [Glossary of operating systems terms](https://en.wikipedia.org/wiki/Glossary_of_operating_systems_terms) | This page is a glossary of Operating systems terminology. A access token: In Microsoft Windows operating systems, an access token contains … | – / 6 / – |
| 1 | [Memory hierarchy](https://en.wikipedia.org/wiki/Memory_hierarchy) | … are useful. For example, a paging algorithm may be considered as a level for virtual memory when designing a computer architecture, and … | – / 7 / 8 |
| 1 | [Memory management](https://en.wikipedia.org/wiki/Memory_management) | … amount of RAM using paging or swapping to secondary storage. The quality of the virtual memory manager can have an extensive … | – / 8 / 6 |
| 0 | [Java (programming language)](https://en.wikipedia.org/wiki/Java_(programming_language)) | … bytecode and runs on its own virtual machine, optimized for low-memory devices such as smartphones and tablet computers. Depending on the … | – / 9 / 4 |
| 0 | [Random-access memory](https://en.wikipedia.org/wiki/Random-access_memory) | … external caches, DRAM, memory paging systems and virtual memory or swap space on a SSD or hard drive. This entire pool of memory may … | – / 10 / 7 |
| 1 | [Operating system](https://en.wikipedia.org/wiki/Operating_system) | … would often crash anyway. Virtual memory The use of virtual memory addressing (such as paging or segmentation) means that the kernel … | – / – / 5 |
| 0 | [Cache (computing)](https://en.wikipedia.org/wiki/Cache_(computing)) | … miss, caches with a demand paging policy read the minimum amount from the backing store. A typical demand-paging virtual memory … | – / – / 9 |

## 10. consensus in distributed systems

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 0 | [Consensus dynamics](https://en.wikipedia.org/wiki/Consensus_dynamics) | Consensus dynamics, also known as agreement dynamics, is an area of research at the intersection of systems theory and graph theory. It … | 1 / 2 / 3 |
| 1 | [Distributed algorithm](https://en.wikipedia.org/wiki/Distributed_algorithm) | … Standard problems solved by distributed algorithms include leader election, consensus, distributed search, spanning tree generation, … | 2 / 3 / 1 |
| 0 | [Split (phylogenetics)](https://en.wikipedia.org/wiki/Split_(phylogenetics)) | … these trees give rise to a consensus tree, and the splits occurring in a smaller fraction of the trees generally give rise to a … | 3 / – / – |
| 0 | [Consensus based optimization](https://en.wikipedia.org/wiki/Consensus_based_optimization) | Consensus-based optimization (CBO) is a multi-agent derivative-free optimization method, designed to obtain solutions for global … | 4 / 9 / – |
| 0 | [Extremal Ensemble Learning](https://en.wikipedia.org/wiki/Extremal_Ensemble_Learning) | … is found by achieving consensus among its member partitions about what the optimal partition is. Reduced-Network Extremal Ensemble … | 5 / – / – |
| 2 | [Chandra–Toueg consensus algorithm](https://en.wikipedia.org/wiki/Chandra%E2%80%93Toueg_consensus_algorithm) | The Chandra–Toueg consensus algorithm, published by Tushar Deepak Chandra and Sam Toueg in 1996, is an algorithm for solving consensus in a … | 6 / – / – |
| 1 | [Distributed ledger](https://en.wikipedia.org/wiki/Distributed_ledger) | A distributed ledger (also called a shared ledger or distributed ledger technology or DLT) is a system whereby replicated, shared, and … | 7 / 1 / 2 |
| 0 | [Concurrent data structure](https://en.wikipedia.org/wiki/Concurrent_data_structure) | … a tightly coupled or a distributed collection of storage modules. Basic principles Concurrent data structures, intended for use in … | 8 / – / 5 |
| 1 | [Brooks–Iyengar algorithm](https://en.wikipedia.org/wiki/Brooks%E2%80%93Iyengar_algorithm) | … are combined and fed into a distributed tracking system. Besides, it was used to combine heterogeneous sensor feeds in the application … | 9 / 4 / 4 |
| 0 | [Random sample consensus](https://en.wikipedia.org/wiki/Random_sample_consensus) | Random sample consensus (RANSAC) is an iterative method to estimate parameters of a mathematical model from a set of observed data that … | 10 / 10 / – |
| 2 | [Paxos (computer science)](https://en.wikipedia.org/wiki/Paxos_(computer_science)) | … may experience failures. Consensus protocols are the basis for the state machine replication approach to distributed computing, as … | – / 5 / 6 |
| 0 | [Hedera (distributed ledger)](https://en.wikipedia.org/wiki/Hedera_(distributed_ledger)) | … known as Hedera, is a distributed ledger which uses a variant of proof of stake to reach consensus. The native cryptocurrency of … | – / 6 / 9 |
| 0 | [Decentralized application](https://en.wikipedia.org/wiki/Decentralized_application) | … run on a blockchain or other distributed ledger system. DApps provide a function or utility to their users with less human intervention. … | – / 7 / 8 |
| 2 | [Raft (algorithm)](https://en.wikipedia.org/wiki/Raft_(algorithm)) | … Raft offers a generic way to distribute a state machine across a cluster of computing systems, ensuring that each node in the cluster … | – / 8 / – |
| 2 | [Byzantine fault](https://en.wikipedia.org/wiki/Byzantine_fault) | … fault is a condition of a system, particularly a distributed computing system, where a fault occurs such that different symptoms are … | – / – / 7 |
| 0 | [Double-spending](https://en.wikipedia.org/wiki/Double-spending) | … chain. Two notable types of consensus mechanisms are proof-of-work and proof-of-stake. By 2007, a number of distributed systems for the … | – / – / 10 |

## 11. lexical analysis parser

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 1 | [Ragel](https://en.wikipedia.org/wiki/Ragel) | … machine compiler and a parser generator. Initially Ragel supported output for C, C++ and Assembly source code, later expanded to … | 1 / 3 / 4 |
| 0 | [Semantic algorithm](https://en.wikipedia.org/wiki/Semantic_algorithm) | … using different methods. Lexical methods use relationships between words, such as synonymy and hierarchical relationships, often … | 2 / – / – |
| 2 | [Parsing](https://en.wikipedia.org/wiki/Parsing) | … context-free grammars Lexical analysis LL parser: a relatively simple linear time parsing algorithm for a limited class of … | 3 / 1 / 1 |
| 0 | [Lexical substitution](https://en.wikipedia.org/wiki/Lexical_substitution) | Lexical substitution is the task of identifying a substitute for a word in the context of a clause. For instance, given the following text: … | 4 / – / – |
| 1 | [Multi-pass compiler](https://en.wikipedia.org/wiki/Multi-pass_compiler) | … multi-pass compiler Lexical analysis This stage of a multi-pass compiler is to remove irrelevant information from the source … | 5 / – / – |
| 0 | [Minimal recursion semantics](https://en.wikipedia.org/wiki/Minimal_recursion_semantics) | … phrase structure grammar and lexical functional grammar. It is suitable for computational language parsing and natural language … | 6 / – / – |
| 0 | [TreeDL](https://en.wikipedia.org/wiki/TreeDL) | … of interface between parser and other subsystems; a source for generation of data types representing a tree in target programming … | 7 / – / – |
| 0 | [Tea (programming language)](https://en.wikipedia.org/wiki/Tea_(programming_language)) | … GNU Regexp, and an XML parser through a SAX parser (XML4J for example). Interpreter alternatives Tea is a proprietary language. Its … | 8 / – / – |
| 0 | [DATR](https://en.wikipedia.org/wiki/DATR) | DATR is a language for lexical knowledge representation. The lexical knowledge is encoded in a network of nodes. Each node has a set of … | 9 / – / – |
| 0 | [Language-theoretic security](https://en.wikipedia.org/wiki/Language-theoretic_security) | … program to validate, the parser is more amenable to verification and static analysis. The programming language Crema, as an example, … | 10 / 9 / – |
| 1 | [History of compiler construction](https://en.wikipedia.org/wiki/History_of_compiler_construction) | … be parsed with an LALR(1) parser, and for this reason LALR parsers are often used by compilers to perform syntax analysis of source … | – / 2 / 3 |
| 1 | [Compiler](https://en.wikipedia.org/wiki/Compiler) | … phases: preprocessing, lexical analysis, parsing, semantic analysis (syntax-directed translation), conversion of input programs to … | – / 4 / 2 |
| 1 | [Syntactic parsing (computational linguistics)](https://en.wikipedia.org/wiki/Syntactic_parsing_(computational_linguistics)) | … parsing is the automatic analysis of syntactic structure of natural language, especially syntactic relations (in dependency grammar) … | – / 5 / 6 |
| 0 | [SemEval](https://en.wikipedia.org/wiki/SemEval) | … and evaluation of lexical resources. The second major area in semantic analysis is the understanding of how different sentence … | – / 6 / 5 |
| 0 | [Rule-based machine translation](https://en.wikipedia.org/wiki/Rule-based_machine_translation) | … sentences on the basis of analysis of both the source and the target languages involved. RBMT has been progressively superseded by more … | – / 7 / 9 |
| 0 | [XPL](https://en.wikipedia.org/wiki/XPL) | … compiler has a hand-written lexical scanner and a mechanically-generated parser. The syntax of the compiler's input language (in this … | – / 8 / 8 |
| 0 | [Io (programming language)](https://en.wikipedia.org/wiki/Io_(programming_language)) | … the above examples. The Io parser intercepts a set of operators defined by the interpreter, and translates them to method calls. For … | – / 10 / – |
| 0 | [Racket (programming language)](https://en.wikipedia.org/wiki/Racket_(programming_language)) | … includes macros, modules, lexical closures, tail calls, delimited continuations, parameters (fluid variables), software contracts, … | – / – / 7 |
| 2 | [Compiler-compiler](https://en.wikipedia.org/wiki/Compiler-compiler) | … is called a parser generator. It handles only syntactic analysis. The input to the parser generator is usually a formal … | – / – / 10 |

## 12. image segmentation

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 0 | [Segmented scan](https://en.wikipedia.org/wiki/Segmented_scan) | In computer science, a segmented scan is a modification of the prefix sum with an equal-sized array of flag bits to denote segment … | 1 / – / – |
| 0 | [Scene text](https://en.wikipedia.org/wiki/Scene_text) | … can be carried out using image based techniques or frequency based techniques. In image based techniques, an image is segmented into … | 2 / 3 / 7 |
| 2 | [Segment Anything](https://en.wikipedia.org/wiki/Segment_Anything) | … Superintelligence Labs) for image and video segmentation. The project was introduced in April 2023 with the Segment Anything Model (SAM), … | 3 / 1 / 5 |
| 0 | [Ternary search](https://en.wikipedia.org/wiki/Ternary_search) | … any two points and in this segment:. Then there are three possibilities: if, then the required maximum can not be located on the left … | 4 / – / – |
| 2 | [U-Net](https://en.wikipedia.org/wiki/U-Net) | … that was developed for image segmentation. The network is based on a fully convolutional neural network whose architecture was … | 5 / 2 / 2 |
| 2 | [Object co-segmentation](https://en.wikipedia.org/wiki/Object_co-segmentation) | In computer vision, object co-segmentation is a special case of image segmentation, which is defined as jointly segmenting semantically … | 6 / 5 / 4 |
| 0 | [Zigzag code](https://en.wikipedia.org/wiki/Zigzag_code) | … the input data into segments of fixed size, and adding sequence of check bits to the data, where each check bit is the exclusive … | 7 / – / – |
| 0 | [Contextual image classification](https://en.wikipedia.org/wiki/Contextual_image_classification) | … are the only informative segments we care about. For images, the principle is same. Find out the patterns and associate proper … | 8 / – / – |
| 0 | [Bartlett's method](https://en.wikipedia.org/wiki/Bartlett%27s_method) | … original N point data segment is split up into K (non-overlapping) data segments, each of length M For each segment, compute the … | 9 / – / – |
| 0 | [Data Language Interface](https://en.wikipedia.org/wiki/Data_Language_Interface) | … that can be retrieved is a segment. Each segment is made up of fields, one of which, typically, will be a key field. The segments are … | 10 / – / – |
| 0 | [Document mosaicing](https://en.wikipedia.org/wiki/Document_mosaicing) | … expensive resources. Each image is segmented into a hierarchy of columns, lines, and words to match the organised sets of features … | – / 4 / 8 |
| 1 | [Image analysis](https://en.wikipedia.org/wiki/Image_analysis) | … capabilities. Examples of image analysis techniques in different fields include: 2D and 3D object recognition, image … | – / 6 / 1 |
| 1 | [Image texture](https://en.wikipedia.org/wiki/Image_texture) | … scenes captured in an image. Image textures are one way that can be used to help in segmentation or classification of images. For … | – / 7 / 3 |
| 2 | [Graph cuts in computer vision and artificial intelligence](https://en.wikipedia.org/wiki/Graph_cuts_in_computer_vision_and_artificial_intelligence) | … (early vision), such as image smoothing, the stereo correspondence problem, image segmentation, object co-segmentation, numerous … | – / 8 / – |
| 1 | [Saliency map](https://en.wikipedia.org/wiki/Saliency_map) | … maps. Saliency as a segmentation problem Saliency estimation may be viewed as an instance of image segmentation. In computer … | – / 9 / 6 |
| 0 | [Data annotation](https://en.wikipedia.org/wiki/Data_annotation) | … of accurately labelled image and video data, often including pixel-level segmentation and temporal tracking across frames.. More … | – / 10 / 10 |
| 1 | [Computer vision](https://en.wikipedia.org/wiki/Computer_vision) | … graph cut were used to solve image segmentation. This decade also marked the first time statistical learning techniques were used in … | – / – / 9 |

## 13. sorting algorithm complexity

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 0 | [Sorted array](https://en.wikipedia.org/wiki/Sorted_array) | … n) or O(n) time for more complex data structures. History John von Neumann wrote the first array sorting program (merge sort) in … | 1 / – / – |
| 0 | [Run of a sequence](https://en.wikipedia.org/wiki/Run_of_a_sequence) | … must be merged to sort a sequence. Definition Let be a sequence of elements from a totally ordered set. A run of is a maximal … | 2 / – / – |
| 1 | [Adaptive sort](https://en.wikipedia.org/wiki/Adaptive_sort) | A sorting algorithm falls into the adaptive sort family if it takes advantage of existing order in its input. It benefits from the … | 3 / – / – |
| 1 | [Tree sort](https://en.wikipedia.org/wiki/Tree_sort) | A tree sort is a sort algorithm that builds a binary search tree from the elements to be sorted, and then traverses the tree (in-order) so … | 4 / – / – |
| 0 | [K-sorted sequence](https://en.wikipedia.org/wiki/K-sorted_sequence) | … there exists no sequential algorithm with a better worst-case complexity. Applications Nearly-sorted sequences are particularly useful … | 5 / – / – |
| 1 | [Internal sort](https://en.wikipedia.org/wiki/Internal_sort) | … slower media can slow the sort process considerably. This issue has implications for different sort algorithms. Some common internal … | 6 / – / – |
| 1 | [Counting sort](https://en.wikipedia.org/wiki/Counting_sort) | … here; i.e., this is a stable sort. Complexity analysis Because the algorithm uses only simple for loops, without recursion or subroutine … | 7 / – / – |
| 1 | [Strand sort](https://en.wikipedia.org/wiki/Strand_sort) | Strand sort is a recursive sorting algorithm that sorts items of a list into increasing order. It has O (n 2) worst-case time complexity, … | 8 / – / – |
| 1 | [Sorting](https://en.wikipedia.org/wiki/Sorting) | … ordered sequence is called "sorting". Sorting is a common operation in many applications, and efficient algorithms have been developed to … | 9 / – / – |
| 1 | [Pairwise sorting network](https://en.wikipedia.org/wiki/Pairwise_sorting_network) | The pairwise sorting network is a sorting network discovered and published by Ian Parberry in 1992 in Parallel Processing Letters. The … | 10 / – / – |
| 1 | [Interpolation sort](https://en.wikipedia.org/wiki/Interpolation_sort) | … limit of. Interpolation tag sort average performance complexity is. Interpolation tag sort algorithm Set a tag array equal to the … | – / 1 / – |
| 2 | [Sorting algorithm](https://en.wikipedia.org/wiki/Sorting_algorithm) | … topic. Classification Sorting algorithms can be classified by: Computational complexity Best, worst and average case behavior in … | – / 2 / 1 |
| 1 | [sort (C++)](https://en.wikipedia.org/wiki/Sort_(C%2B%2B)) | … faster than other algorithms like heap sort with optimal worst-case complexity, and where the worst-case quadratic complexity … | – / 3 / 8 |
| 0 | [Parallel external memory](https://en.wikipedia.org/wiki/Parallel_external_memory) | … algorithm (PEM_DIST_SORT) uses a PEM prefix sum algorithm to calculate the prefix sum with the optimal I/O complexity. This … | – / 4 / – |
| 1 | [Bucket sort](https://en.wikipedia.org/wiki/Bucket_sort) | … be considered a comparison sort algorithm. The computational complexity depends on the algorithm used to sort each bucket, the number of … | – / 5 / 5 |
| 1 | [Slowsort](https://en.wikipedia.org/wiki/Slowsort) | … (a parody of optimal algorithms and complexity analysis). Algorithm Slowsort is a recursive algorithm. It sorts in-place. It is … | – / 6 / – |
| 1 | [Merge sort](https://en.wikipedia.org/wiki/Merge_sort) | … is stable. Plugging such an algorithm into merge sort increases its complexity to the non- linearithmic, but still quasilinear, O (n (log … | – / 7 / 2 |
| 1 | [X + Y sorting](https://en.wikipedia.org/wiki/X_%2B_Y_sorting) | … As with comparison sorting and integer sorting more generally, algorithms for this problem can be based only on comparisons of … | – / 8 / – |
| 1 | [Bead sort](https://en.wikipedia.org/wiki/Bead_sort) | Bead sort, also called gravity sort, is a natural sorting algorithm, developed by Joshua J. Arulanandham, Cristian S. Calude and Michael J. … | – / 9 / – |
| 0 | [In-place algorithm](https://en.wikipedia.org/wiki/In-place_algorithm) | … selection sort, insertion sort, heapsort, and Shell sort. These algorithms require only a few pointers, so their space complexity is O … | – / 10 / 6 |
| 0 | [Algorithm](https://en.wikipedia.org/wiki/Algorithm) | … questions of computational complexity and with the mathematical analysis of particular algorithms. Representations Algorithms can be … | – / – / 3 |
| 1 | [Quicksort](https://en.wikipedia.org/wiki/Quicksort) | … efficient, general-purpose sorting algorithm. Quicksort was developed by British computer scientist Tony Hoare in 1959 and published in … | – / – / 4 |
| 0 | [Priority queue](https://en.wikipedia.org/wiki/Priority_queue) | … nodes. From a computational-complexity standpoint, priority queues are congruent to sorting algorithms. The section on the equivalence of … | – / – / 7 |
| 1 | [Radix sort](https://en.wikipedia.org/wiki/Radix_sort) | … are faster parallel sorting algorithms available, for example optimal complexity O(log(n)) are those of the Three Hungarians and … | – / – / 9 |
| 0 | [Quickselect](https://en.wikipedia.org/wiki/Quickselect) | … Like the related quicksort sorting algorithm, it was developed by Tony Hoare, and thus is also known as Hoare's selection algorithm. … | – / – / 10 |

## 14. turing machine

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 1 | [Enumerator (computer science)](https://en.wikipedia.org/wiki/Enumerator_(computer_science)) | An enumerator is a Turing machine with an attached printer. The Turing machine can use that printer as an output device to print strings. … | 1 / 4 / – |
| 1 | [Turing reduction](https://en.wikipedia.org/wiki/Turing_reduction) | In computability theory, a Turing reduction from a decision problem to a decision problem is an oracle machine that decides problem given … | 2 / 3 / 4 |
| 1 | [Description number](https://en.wikipedia.org/wiki/Description_number) | … that arise in the theory of Turing machines. They are very similar to Gödel numbers, and are also occasionally called "Gödel numbers" in … | 3 / 1 / – |
| 1 | [Recursively enumerable language](https://en.wikipedia.org/wiki/Recursively_enumerable_language) | … i.e., if there exists a Turing machine which will enumerate all valid strings of the language. These are generated by unrestricted … | 4 / – / – |
| 1 | [Recursive language](https://en.wikipedia.org/wiki/Recursive_language) | … recursive if there exists a Turing machine that decides the formal language. In theoretical computer science, such always-halting Turing … | 5 / – / – |
| 0 | [Next-bit test](https://en.wikipedia.org/wiki/Next-bit_test) | … polynomial: Probabilistic Turing machines We can also define the next-bit test in terms of probabilistic Turing machines, although this … | 6 / – / – |
| 0 | [Truth-table reduction](https://en.wikipedia.org/wiki/Truth-table_reduction) | … reductions are related to Turing reductions, and strictly weaker. (That is, not every Turing reduction between sets can be performed by … | 7 / – / – |
| 0 | [Turing tarpit](https://en.wikipedia.org/wiki/Turing_tarpit) | … that models like the Turing machine failed to address. The term has since become associated with esoteric programming languages … | 8 / – / – |
| 0 | [Reduction (computability theory)](https://en.wikipedia.org/wiki/Reduction_(computability_theory)) | … A set of natural numbers is Turing reducible to a set if and only if there is an oracle Turing machine that, when run with as its oracle … | 9 / – / – |
| 1 | [Computation history](https://en.wikipedia.org/wiki/Computation_history) | … is an accepting state. Turing machines Computation histories are more commonly used in reference to Turing machines. The … | 10 / – / – |
| 2 | [Turing completeness](https://en.wikipedia.org/wiki/Turing_completeness) | … automaton) is said to be Turing-complete or computationally universal if it can be used to simulate any Turing machine (devised by … | – / 2 / 1 |
| 2 | [Turing machine equivalents](https://en.wikipedia.org/wiki/Turing_machine_equivalents) | A Turing machine is a hypothetical computing device, first conceived by Alan Turing in 1936. Turing machines manipulate symbols on a … | – / 5 / – |
| 1 | [Computability](https://en.wikipedia.org/wiki/Computability) | … notions weaker than Turing machines are studied in automata theory, while computability notions stronger than Turing machines are … | – / 6 / 7 |
| 1 | [Church–Turing thesis](https://en.wikipedia.org/wiki/Church%E2%80%93Turing_thesis) | … if it is computable by a Turing machine. The thesis is named after American mathematician Alonzo Church and the British mathematician … | – / 7 / 3 |
| 1 | [Busy beaver](https://en.wikipedia.org/wiki/Busy_beaver) | … used in the game are Turing machines, one of the first mathematical models of computation. A Turing machine consists of an … | – / 8 / 6 |
| 1 | [Hypercomputation](https://en.wikipedia.org/wiki/Hypercomputation) | … provide outputs that are not Turing-computable. For example, a machine that could solve the halting problem would be a hypercomputer; so … | – / 9 / – |
| 0 | [Universality probability](https://en.wikipedia.org/wiki/Universality_probability) | … that concerns universal Turing machines. Background A Turing machine is a basic model of computation. Some Turing machines might be … | – / 10 / – |
| 1 | [Halting problem](https://en.wikipedia.org/wiki/Halting_problem) | … and program, usually via a Turing machine. The proof then shows, for any program f that might determine whether programs halt, that a … | – / – / 2 |
| 0 | [Algorithm](https://en.wikipedia.org/wiki/Algorithm) | … as descriptors of machines in metaphorical ways was already practiced by Alan Turing with terms such as "memory", "search" and … | – / – / 5 |
| 0 | [Turing degree](https://en.wikipedia.org/wiki/Turing_degree) | … A set X is said to be Turing reducible to a set Y if there is an oracle Turing machine that decides membership in X when given an … | – / – / 8 |
| 0 | [Computable number](https://en.wikipedia.org/wiki/Computable_number) | … using μ-recursive functions, Turing machines, or λ-calculus as the formal representation of algorithms. The set of computable numbers is … | – / – / 9 |
| 0 | [Entscheidungsproblem](https://en.wikipedia.org/wiki/Entscheidungsproblem) | … functions computable by a Turing machine (or equivalently, by those expressible in the lambda calculus). This assumption is now known … | – / – / 10 |

## 15. ray tracing

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 1 | [Trace tree](https://en.wikipedia.org/wiki/Trace_tree) | A trace tree is a data structure that is used in the runtime compilation of programming code. Trace trees are used in tracing just-in-time … | 1 / – / – |
| 2 | [Cone tracing](https://en.wikipedia.org/wiki/Cone_tracing) | Cone tracing and beam tracing are a derivative of the ray tracing algorithm that replaces rays, which have no thickness, with "thick" rays … | 2 / 3 / 5 |
| 1 | [Eric Haines](https://en.wikipedia.org/wiki/Eric_Haines) | … the book An Introduction to Ray Tracing and co-edited the book Ray Tracing Gems. Eric Haines earned an M.S. in 1986 from Cornell … | 3 / 6 / 7 |
| 1 | [Ray tracing (physics)](https://en.wikipedia.org/wiki/Ray_tracing_(physics)) | In physics, ray tracing is a method for calculating the path of waves or particles through a system with regions of varying propagation … | 4 / 2 / 3 |
| 1 | [Bounding volume hierarchy](https://en.wikipedia.org/wiki/Bounding_volume_hierarchy) | … in collision detection and ray tracing. Although wrapping objects in bounding volumes and performing collision tests on them before … | 5 / 5 / 6 |
| 0 | [Line–plane intersection](https://en.wikipedia.org/wiki/Line%E2%80%93plane_intersection) | … then equal to Uses In the ray tracing method of computer graphics a surface can be represented as a set of pieces of planes. The … | 6 / – / – |
| 1 | [Reflection (computer graphics)](https://en.wikipedia.org/wiki/Reflection_(computer_graphics)) | … are commonly computed using ray tracing whereas approximate reflections can usually be computed faster by using simpler methods such as … | 7 / 9 / 8 |
| 0 | [Token-based replay](https://en.wikipedia.org/wiki/Token-based_replay) | … its model by replaying each trace on the model (in Petri net notation). Using the four counters produced tokens, consumed tokens, missing … | 8 / – / – |
| 1 | [Bounding interval hierarchy](https://en.wikipedia.org/wiki/Bounding_interval_hierarchy) | … performance (or real-time) ray tracing and may be especially useful for dynamic scenes. The BIH was first presented under the name of … | 9 / – / – |
| 1 | [POV-Ray](https://en.wikipedia.org/wiki/POV-Ray) | The Persistence of Vision Ray Tracer, most commonly acronymed as POV-Ray, is a cross-platform ray-tracing program that generates images … | 10 / – / – |
| 2 | [Ray tracing (graphics)](https://en.wikipedia.org/wiki/Ray_tracing_(graphics)) | In 3D computer graphics, ray tracing is a technique for modeling light transport for use in a wide variety of rendering algorithms for … | – / 1 / 1 |
| 2 | [Path tracing](https://en.wikipedia.org/wiki/Path_tracing) | … on earlier, more limited, ray tracing algorithms. Path tracing is used to create photorealistic images for artistic purposes, and for … | – / 4 / 2 |
| 0 | [3D computer graphics](https://en.wikipedia.org/wiki/3D_computer_graphics) | … to Appel, rather than rays followed outward from the lamps. Distributed ray tracing, published in 1984 by Robert L. Cook, Thomas … | – / 7 / 4 |
| 1 | [Spatiotemporal reservoir resampling](https://en.wikipedia.org/wiki/Spatiotemporal_reservoir_resampling) | … because relatively few rays can be traced per pixel while maintaining an acceptable frame rate. It can also be used to speed up … | – / 8 / 10 |
| 1 | [Rendering equation](https://en.wikipedia.org/wiki/Rendering_equation) | … of equations. In distributed ray tracing, the integral on the right side of the equation may be evaluated using Monte Carlo integration by … | – / 10 / 9 |

## 16. sql injection attack

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 0 | [SQL:2008](https://en.wikipedia.org/wiki/SQL:2008) | SQL:2008 is the sixth revision of the ISO and ANSI standard for the SQL database query language. It was formally adopted in July 2008. The … | 1 / – / – |
| 0 | [SQL:2003](https://en.wikipedia.org/wiki/SQL:2003) | SQL:2003 is the fifth revision of the SQL database query language. The standard consists of 9 parts which are described in detail in SQL. … | 2 / – / – |
| 0 | [Wargame (hacking)](https://en.wikipedia.org/wiki/Wargame_(hacking)) | … and assembly language), code injection, SQL injections, cross-site scripting, exploits, IP address spoofing, forensics, and other hacking … | 3 / 1 / 1 |
| 0 | [SQL:2016](https://en.wikipedia.org/wiki/SQL:2016) | SQL:2016 or ISO/IEC 9075:2016 (under the general title "Information technology – Database languages – SQL") is the eighth revision of the … | 4 / – / – |
| 0 | [Module SQL](https://en.wikipedia.org/wiki/Module_SQL) | Module SQL is a method of combining the computing power of a programming language and the database manipulation capabilities of SQL. Module … | 5 / – / – |
| 2 | [Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) | … by reducing or eliminating SQL injection attacks A prepared statement takes the form of a pre-compiled template into which constant … | 6 / 2 / 2 |
| 0 | [SQL/PSM](https://en.wikipedia.org/wiki/SQL/PSM) | SQL/PSM (SQL /Persistent Stored Modules) is an ISO standard mainly defining an extension of SQL with a procedural language for use in … | 7 / – / – |
| 0 | [Hekaton (database)](https://en.wikipedia.org/wiki/Hekaton_(database)) | Hekaton (also known as SQL Server In-Memory OLTP) is an in-memory database for OLTP workloads built into Microsoft SQL Server. Hekaton was … | 8 / – / – |
| 1 | [Language-theoretic security](https://en.wikipedia.org/wiki/Language-theoretic_security) | … parser differentials. In a SQL injection attack, for example, an attacker is able to cause the application with which they are … | 9 / 3 / 3 |
| 0 | [Transact-SQL](https://en.wikipedia.org/wiki/Transact-SQL) | Transact-SQL (T-SQL) is an extension of SQL used by Microsoft SQL products and services, including Microsoft SQL Server, and by SAP … | 10 / – / – |
| 0 | [Black October (information security)](https://en.wikipedia.org/wiki/Black_October_(information_security)) | … unauthenticated SQL injection flaw On October 20, 2026, Oracle released a security patch for a security flaw in E-Business … | – / 4 / 6 |
| 1 | [Vulnerability (computer security)](https://en.wikipedia.org/wiki/Vulnerability_(computer_security)) | … URL link (reflected XSS). Attackers can also insert malicious code into the domain object model. SQL injection and similar attacks … | – / 5 / 4 |
| 1 | [Secure coding](https://en.wikipedia.org/wiki/Secure_coding) | … paths and shells. (See SQL injection for a similar attack.) | – / 6 / 5 |
| 0 | [Security of the Java software platform](https://en.wikipedia.org/wiki/Security_of_the_Java_software_platform) | … improper construction of SQL queries leading to SQL injection vulnerabilities) However, much discussion of Java security focusses on … | – / 7 / 9 |
| 0 | [Salt (cryptography)](https://en.wikipedia.org/wiki/Salt_(cryptography)) | … Without a salt, a successful SQL injection attack may yield easily crackable passwords. Because many users re-use passwords for multiple … | – / 8 / 7 |
| 0 | [Call graph](https://en.wikipedia.org/wiki/Call_graph) | … of program execution or code injection attacks. Software Free software call graph generators Run-time call graph (most of tools listed … | – / 9 / 10 |
| 0 | [Delimiter](https://en.wikipedia.org/wiki/Delimiter) | … Well-known examples include SQL injection and cross-site scripting in the context of SQL and HTML, respectively. Solutions Multiple … | – / 10 / 8 |

## 17. word embeddings

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 2 | [Embedding (machine learning)](https://en.wikipedia.org/wiki/Embedding_(machine_learning)) | … vectors. The resulting embeddings vary by type, including word embeddings for text (e.g., Word2Vec), image embeddings for visual … | 1 / 3 / 1 |
| 0 | [False nearest neighbor algorithm](https://en.wikipedia.org/wiki/False_nearest_neighbor_algorithm) | … algorithm for estimating the embedding dimension. The concept was proposed by Kennel et al. (1992). The main idea is to examine how the … | 2 / – / – |
| 1 | [Sentence embedding](https://en.wikipedia.org/wiki/Sentence_embedding) | … averaging non-contextual word embeddings. SBERT later achieved superior sentence embedding performance by fine tuning BERT's [CLS] … | 3 / 1 / 2 |
| 0 | [Text-to-image personalization](https://en.wikipedia.org/wiki/Text-to-image_personalization) | … so, models either optimize word-embeddings, fine-tune the generative model itself, or employ a mixture of both … | 4 / 4 / 4 |
| 0 | [Greedy embedding](https://en.wikipedia.org/wiki/Greedy_embedding) | … graph theory, greedy embedding is a process of assigning coordinates to the nodes of a telecommunications network in order to … | 5 / – / – |
| 2 | [ELMo](https://en.wikipedia.org/wiki/ELMo) | ELMo (embeddings from language model) is a word embedding method for representing a sequence of words as a corresponding sequence of … | 6 / 2 / 3 |
| 0 | [Manifold alignment](https://en.wikipedia.org/wiki/Manifold_alignment) | … alignment, finding embeddings for both data sets at the same time. A similar effect can also be achieved with "two-step" … | 7 / 9 / – |
| 0 | [GNRS conjecture](https://en.wikipedia.org/wiki/GNRS_conjecture) | … the stretch factor of embeddings, and the approximation ratio of multi-commodity flow problems. It is named after Anupam Gupta, … | 8 / – / – |
| 0 | [Graph embedding](https://en.wikipedia.org/wiki/Graph_embedding) | … topological graph theory, an embedding (also spelled imbedding) of a graph on a surface is a representation of on in which points of are … | 9 / – / – |
| 0 | [Atom (programming language)](https://en.wikipedia.org/wiki/Atom_(programming_language)) | … for designing real-time embedded software. History Originally intended as a high-level hardware description language (HDL), Atom was … | 10 / – / – |
| 0 | [Forth (programming language)](https://en.wikipedia.org/wiki/Forth_(programming_language)) | … Forth Standard describes the words used for I/O. All modern Forth systems use normal text files for source, even if they are embedded. An … | – / 5 / 5 |
| 1 | [Knowledge graph embedding](https://en.wikipedia.org/wiki/Knowledge_graph_embedding) | … measures the distance of the embedding of the head from the embedding of tail given the embedding of the relation. In other words, it … | – / 6 / 6 |
| 0 | [Contrastive language–image pre-training](https://en.wikipedia.org/wiki/Contrastive_language%E2%80%93image_pre-training) | … original report is called "embedding dimension". For example, in the original OpenAI model, the ResNet models have embedding dimensions … | – / 7 / – |
| 0 | [Quantum natural language processing](https://en.wikipedia.org/wiki/Quantum_natural_language_processing) | … (NLP). It computes word embeddings as parameterised quantum circuits that can solve NLP tasks faster than any classical … | – / 8 / – |
| 0 | [Machine translation software usability](https://en.wikipedia.org/wiki/Machine_translation_software_usability) | … has many rules for creating words in the speech and writing of popular culture. Two such rules are: (a) The reverse spelling of words … | – / 10 / – |
| 0 | [Large language model](https://en.wikipedia.org/wiki/Large_language_model) | … marked by the refinement of word embeddings (e.g., Word2Vec by Mikolov in 2013) and sequence-to-sequence (seq2seq) models using LSTM. In … | – / – / 7 |
| 0 | [Vision transformer](https://en.wikipedia.org/wiki/Vision_transformer) | … multiplication. These vector embeddings are then processed by a transformer encoder as if they were token embeddings. ViTs were designed … | – / – / 8 |
| 0 | [Operating system](https://en.wikipedia.org/wiki/Operating_system) | … operating systems), such as embedded and real-time systems, exist for many applications. Security-focused operating systems also exist. … | – / – / 9 |
| 0 | [Modula-2](https://en.wikipedia.org/wiki/Modula-2) | … [2,3,4] defines 40 reserved words: Built-in identifiers PIM [3,4] defines 29 built-in identifiers: Embedded system use Cambridge … | – / – / 10 |

## 18. inverted index

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 2 | [Inverted index](https://en.wikipedia.org/wiki/Inverted_index) | In information science, an inverted index is a database index storing a mapping from content, such as words or numbers, to its locations in … | 1 / 1 / 1 |
| 0 | [Compressed data structure](https://en.wikipedia.org/wiki/Compressed_data_structure) | … patterns, as opposed to the inverted index, which can support only word-based searches. In addition, inverted indexes do not have the … | 2 / 3 / 4 |
| 1 | [Substring index](https://en.wikipedia.org/wiki/Substring_index) | … is often used for substring indexes. But this is ambiguous, as it is also used for regular word indexes such as inverted files and … | 3 / 6 / 7 |
| 2 | [Postings list](https://en.wikipedia.org/wiki/Postings_list) | … of postings lists include: Inverted index: A form of postings list that points from terms to documents. Impact-ordered postings: Lists … | 4 / 9 / – |
| 1 | [BitFunnel](https://en.wikipedia.org/wiki/BitFunnel) | … signatures instead of an inverted index in an attempt to reduce operations cost. History Progress on the implementation of BitFunnel … | 5 / 4 / 5 |
| 0 | [Polyphase matrix](https://en.wikipedia.org/wiki/Polyphase_matrix) | … the signal into even and odd indexed values before the wavelet transformation: The arrows and denote left and right shifting, … | 6 / 5 / 6 |
| 1 | [Database index](https://en.wikipedia.org/wiki/Database_index) | … stored in a GIN (Generalized inverted index) to reduce complexity of lookup to about time Types of indexes Bitmap index A bitmap index … | 7 / 7 / 2 |
| 0 | [Explicit semantic analysis](https://en.wikipedia.org/wiki/Explicit_semantic_analysis) | … histograms, stored in an inverted index. Using this inverted index, one can find for any word the set of Wikipedia articles containing … | 8 / 2 / 3 |
| 0 | [Janus (reversible computing programming language)](https://en.wikipedia.org/wiki/Janus_(reversible_computing_programming_language)) | … together with a program inverter and an invertible self-interpreter, in 2007 by Tetsuo Yokoyama and Robert Glück. A Janus inverter … | 9 / 8 / 8 |
| 0 | [Indexed file](https://en.wikipedia.org/wiki/Indexed_file) | An indexed file is a computer file with an index that allows random access to any record given its key, data which identifies a record … | 10 / – / – |
| 0 | [Slop (search algorithms)](https://en.wikipedia.org/wiki/Slop_(search_algorithms)) | … exact sequence stored in the inverted index. When a slop value is applied, the algorithm calculates the number of "moves" required to … | – / 10 / – |
| 0 | [Bit array](https://en.wikipedia.org/wiki/Bit_array) | … be managed by applying an index to the array. Assuming its size (or length) to be n bits, the array can be used to specify a subset of … | – / – / 9 |
| 0 | [Grid file](https://en.wikipedia.org/wiki/Grid_file) | … method of storing these indexes on disk to perform complex data lookups. It provides a grid of n -dimensions where n represents how … | – / – / 10 |

## 19. functional programming language

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 0 | [Lists of programming languages](https://en.wikipedia.org/wiki/Lists_of_programming_languages) | There are thousands of programming languages. These are listed in various ways: List of programming languages List of programming languages … | 1 / – / – |
| 0 | [Tom (programming language)](https://en.wikipedia.org/wiki/Tom_(programming_language)) | Tom is a programming language particularly well-suited for programming various transformations on tree structures and XML -based documents. … | 2 / – / – |
| 0 | [Authoring system](https://en.wikipedia.org/wiki/Authoring_system) | … includes an authoring language, a programming language built (or extended) with functionality for representing the tutoring system. … | 3 / 8 / – |
| 0 | [Split-C](https://en.wikipedia.org/wiki/Split-C) | … parallel extension of the C programming language. The Split-C project website describes Split-C as: a parallel extension of the C … | 4 / – / – |
| 0 | [List of C-family programming languages](https://en.wikipedia.org/wiki/List_of_C-family_programming_languages) | The C-family programming languages share significant features of the C programming language. Many of these 70 languages were influenced by … | 5 / – / – |
| 0 | [Little b (programming language)](https://en.wikipedia.org/wiki/Little_b_(programming_language)) | Little b is a domain-specific programming language, more specifically, a modeling language, designed to build modular mathematical models … | 6 / – / – |
| 1 | [Concatenative programming language](https://en.wikipedia.org/wiki/Concatenative_programming_language) | A concatenative programming language is a point-free computer programming language in which all expressions denote functions, and the … | 7 / 1 / – |
| 0 | [Structured text](https://en.wikipedia.org/wiki/Structured_text) | … (IF-THEN-ELSE; CASE) Functions (SQRT(), SIN()) Sample program Unlike in some other programming languages, there is no fall … | 8 / – / – |
| 1 | [Frenetic (programming language)](https://en.wikipedia.org/wiki/Frenetic_(programming_language)) | … a see-every- packet programming paradigm. Hence Frenetic is a functional reactive programming language operating at a packet … | 9 / – / – |
| 0 | [Fail-stop](https://en.wikipedia.org/wiki/Fail-stop) | … the "+" operator in many programming languages is not associative because of the possibility of floating-point overflow. Repairing … | 10 / – / – |
| 1 | [List of programming languages by type](https://en.wikipedia.org/wiki/List_of_programming_languages_by_type) | … programming languages Aspect-oriented programming enables developers to add new functions to code, known as … | – / 2 / – |
| 0 | [Inductive programming](https://en.wikipedia.org/wiki/Inductive_programming) | … on the programming language used, there are several kinds of inductive programming. Inductive functional … | – / 3 / – |
| 0 | [Language interoperability](https://en.wikipedia.org/wiki/Language_interoperability) | … for optimisation. Foreign function interfaces Foreign function interfaces (FFI) allow programs written in one language to call … | – / 4 / – |
| 0 | [List of programming languages for artificial intelligence](https://en.wikipedia.org/wiki/List_of_programming_languages_for_artificial_intelligence) | … is a high-level functional programming language based on the Erlang VM. Its machine-learning ecosystem includes Nx for … | – / 5 / – |
| 2 | [ISWIM](https://en.wikipedia.org/wiki/ISWIM) | … in the development of programming languages, especially functional programming languages such as SASL, Miranda, ML, Haskell and … | – / 6 / – |
| 1 | [Oz (programming language)](https://en.wikipedia.org/wiki/Oz_(programming_language)) | Oz is a multiparadigm programming language, developed in the Programming Systems Lab at Université catholique de Louvain, for … | – / 7 / – |
| 0 | [List of JVM languages](https://en.wikipedia.org/wiki/List_of_JVM_languages) | … object-oriented and functional programming language Groovy (no longer in top 50, is one of 51–100, at one point at #15; #30 at … | – / 9 / – |
| 0 | [Dynamic programming language](https://en.wikipedia.org/wiki/Dynamic_programming_language) | A dynamic programming language is a type of programming language that allows various operations to be determined and executed at runtime. … | – / 10 / – |
| 0 | [C (programming language)](https://en.wikipedia.org/wiki/C_(programming_language)) | … of the most important functions of a programming language is to provide facilities for managing memory and the objects that are … | – / – / 1 |
| 0 | [Programming language](https://en.wikipedia.org/wiki/Programming_language) | … which was supported by newer programming languages. Lisp, implemented in 1958, was the first functional programming language. Unlike … | – / – / 2 |
| 0 | [C++](https://en.wikipedia.org/wiki/C%2B%2B) | … as an extension of the C programming language, adding object-oriented (OOP) functionality and later expanding significantly with the … | – / – / 3 |
| 0 | [Compiler](https://en.wikipedia.org/wiki/Compiler) | … the compiler for the A-0 programming language (and coined the term compiler to describe it), although the A-0 compiler functioned more … | – / – / 4 |
| 0 | [Python (programming language)](https://en.wikipedia.org/wiki/Python_(programming_language)) | … high-level, general-purpose programming language that emphasizes code readability, simplicity, and ease-of-writing with the use of … | – / – / 5 |
| 1 | [Lisp (programming language)](https://en.wikipedia.org/wiki/Lisp_(programming_language)) | … Lisp is a general-purpose programming language and thus has a large language standard including many built-in data types, functions, … | – / – / 6 |
| 2 | [Haskell](https://en.wikipedia.org/wiki/Haskell) | … statically typed, purely functional programming language with type inference and lazy evaluation. Haskell pioneered several … | – / – / 7 |
| 0 | [Recursion (computer science)](https://en.wikipedia.org/wiki/Recursion_(computer_science)) | … + Data Structures = Programs, 1976 Most computer programming languages support recursion by allowing a function to call itself … | – / – / 8 |
| 0 | [String (computer science)](https://en.wikipedia.org/wiki/String_(computer_science)) | … about a string. The set of functions and their names varies depending on the computer programming language. The most basic example of a … | – / – / 9 |
| 0 | [Control flow](https://en.wikipedia.org/wiki/Control_flow) | … have been devised for programming languages. This section describes notable constructs; it is organized by … | – / – / 10 |

## 20. cache coherence

| Label | Article | Snippet | Ranks |
|---|---|---|---|
| 2 | [Directory-based coherence](https://en.wikipedia.org/wiki/Directory-based_coherence) | Directory-based coherence is a mechanism to handle cache coherence problem in distributed shared memory (DSM) a.k.a. non-uniform memory … | 1 / 1 / 1 |
| 2 | [Directory-based cache coherence](https://en.wikipedia.org/wiki/Directory-based_cache_coherence) | … engineering, directory-based cache coherence is a type of cache coherence mechanism, where directories are used to manage caches in place … | 2 / 2 / 5 |
| 0 | [Mutual coherence (linear algebra)](https://en.wikipedia.org/wiki/Mutual_coherence_(linear_algebra)) | In linear algebra, mutual coherence (or simply coherence) measures the maximum similarity between any two columns of a matrix, defined as … | 3 / – / – |
| 1 | [Distributed cache](https://en.wikipedia.org/wiki/Distributed_cache) | In computing, a distributed cache is an extension of the traditional concept of cache used in a single locale. A distributed cache may span … | 4 / 3 / 4 |
| 0 | [Babel function](https://en.wikipedia.org/wiki/Babel_function) | … also known as cumulative coherence function (CCF), measures the maximum combined similarity between one fixed building block (called … | 5 / – / – |
| 1 | [Cache control instruction](https://en.wikipedia.org/wiki/Cache_control_instruction) | … the need for expensive cache coherency in a manycore machine. The disadvantage is that it requires significantly different … | 6 / 9 / 8 |
| 0 | [Cache pollution](https://en.wikipedia.org/wiki/Cache_pollution) | Cache pollution describes situations where an executing computer program loads data into CPU cache unnecessarily, thus causing other useful … | 7 / – / – |
| 0 | [Coherence (signal processing)](https://en.wikipedia.org/wiki/Coherence_(signal_processing)) | In signal processing, the coherence is a statistic that can be used to examine the relation between two signals or data sets. It is … | 8 / – / – |
| 0 | [Modified Harvard architecture](https://en.wikipedia.org/wiki/Modified_Harvard_architecture) | … be aware of issues such as cache coherency, if the store doesn't modify or invalidate a cached copy of the instruction in an instruction … | 9 / 6 / 7 |
| 1 | [Shared memory](https://en.wikipedia.org/wiki/Shared_memory) | … processors; lack of data coherence: whenever one cache is updated with information that may be used by other processors, the change … | 10 / 4 / 2 |
| 1 | [Manycore processor](https://en.wikipedia.org/wiki/Manycore_processor) | … system. Motivation Cache coherency is an issue limiting the scaling of multicore processors. Manycore processors may bypass this … | – / 5 / 6 |
| 0 | [The Machine (computer architecture)](https://en.wikipedia.org/wiki/The_Machine_(computer_architecture)) | … attached memory is not cache coherent and requires software to be aware of this property. Since traditional locks need cache … | – / 7 / 9 |
| 1 | [Cache (computing)](https://en.wikipedia.org/wiki/Cache_(computing)) | … protocols between the cache managers that keep the data consistent are associated with cache coherence. Prefetch On a cache read … | – / 8 / 3 |
| 0 | [Concurrent data structure](https://en.wikipedia.org/wiki/Concurrent_data_structure) | … modify that location. On a cache-coherent multiprocessor (one in which processors have local caches that are updated by hardware to keep … | – / 10 / 10 |
