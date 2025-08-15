from CFGtoGNF import CFGtoGNFConverter
from GNFtoNPDA import GNFtoNPDAConvertor
  
cfg = {
    'S': [['a', 'S', 'b'], ['a', 'b'], ['b', 'b']]
    
    # 'S': [['A', 'B']],
    # 'A': [['a', 'A'], ['b', 'B'], ['b']],
    # 'B': [['b']]
    
    # 'S': [['A', 'B'], ['a', 'B']],
    # 'A': [['a', 'a', 'b'], ['ε']],
    # 'B': [['b', 'b', 'A']]
    
    # 'S': [['a', 'b', 'S', 'b'], ['a', 'a']]
    
    # 'S': [['a', 'S', 'b'], ['b', 'S', 'a'], ['ε']]
    
    # 'S': [['a', 'S', 'b', 'b'], ['a']]
}
converter = CFGtoGNFConverter(cfg, 'S')
converter.remove_left_recursion()
converter.eliminate_epsilon()
converter.eliminate_unit_productions()
converter.eliminate_useless()
gnf = converter.convert_to_gnf()
converter.print_gnf()

print('-------------------------------')

npda = GNFtoNPDAConvertor.gnf_to_npda(gnf, 'S')
npda.print_transitions()