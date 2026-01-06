try:
    from graphviz import Digraph
except ImportError:
    print("This script requires the 'graphviz' python library.")
    print("Please install it using: pip install graphviz")
    exit(1)

import os

# Check if system graphviz is installed
# Usually requires 'dot' in PATH.
def create_mash_diagram():
    dot = Digraph(comment='MASH Pathway', format='png')
    dot.attr(rankdir='TB')  # Top to Bottom
    dot.attr('node', fontname='SimHei') # Attempt to use a common Chinese font, though might vary by OS

    # Define Nodes
    # Using HTML-like labels for better formatting if needed, or standard strings
    dot.node('A', 'MASH微环境信号', shape='box', style='filled', fillcolor='#ffe6e6')
    dot.node('B', 'LXR/TMEM176A轴', shape='ellipse', style='filled', fillcolor='#e6e6ff')
    dot.node('C', 'HSCs胆固醇反向转运能力\n(受损)', shape='box', style='dashed')
    dot.node('D', '细胞内胆固醇蓄积', shape='box', style='filled', fillcolor='#ffffcc')
    dot.node('E', '信号通路激活\n(TLR4/NF-κB 或 TGF-β/Smad)', shape='diamond', style='filled', fillcolor='#e6ffe6')
    dot.node('F', 'HSCs活化', shape='box', style='rounded,filled', fillcolor='#ffcc99')
    dot.node('G', '肝纤维化进程', shape='doubleoctagon', style='filled', fillcolor='#ff9999')

    # Define Edges
    dot.edge('A', 'B', label='抑制', color='red', fontcolor='red')
    dot.edge('B', 'C', label='导致')
    dot.edge('C', 'D', label='引起')
    dot.edge('D', 'E', label='激活')
    dot.edge('E', 'F', label='驱动')
    dot.edge('F', 'G', label='促进')

    # Output
    output_path = 'mash_mechanism_diagram'
    try:
        dot.render(output_path, view=False)
        print(f"Diagram generated: {output_path}.png")
    except Exception as e:
        print(f"Error generating diagram (ensure Graphviz system binary is installed): {e}")

if __name__ == '__main__':
    create_mash_diagram()
