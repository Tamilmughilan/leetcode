class HuffmanNode:
    def __init__(self,symbol=None,frequency=None,left=None,right=None):
        self.symbol = symbol
        self.frequency = frequency
        self.left = left
        self.right = right


class HuffmanTree:
    def __init__(self,data):
        self.root = self.build_tree(data)
        self.codewords = {}
        self.generate_codewords(self.root," ")

    
    def build_tree(self,data):
        freq_dict = {}

        for symbol in data:
            if symbol  in freq_dict:
                freq_dict[symbol]+=1
            else:
                freq_dict[symbol]=1
        
        nodes = [HuffmanNode(symbol=symbol,frequency=frequency) for symbol,frequency in freq_dict.items()]

        while len(nodes)>1:
            nodes.sort(key=lambda x:x.frequency)
            left = nodes.pop(0)
            right = nodes.pop(0)

            new_node = HuffmanNode(symbol=None,frequency=left.frequency+right.frequency,left=left,right=right)

            nodes.append(new_node)
        return nodes[0]
    
    def generate_codewords(self,node,prefix):
        if node.symbol is not None:
            self.codewords[node.symbol] = prefix
        else:
            self.generate_codewords(node.left,prefix+'0')
            self.generate_codewords(node.right,prefix+'1')

    
    def encode(self,data):
        encoded_data = "".join(self.codewords[symbol] for symbol in data)
        return encoded_data

    def decode(self,encoded_data):
        decoded_data = ""
        current_node= self.root

        for bit in encoded_data:
            if bit == '0':
                current_node = current_node.left
            else:
                current_node = current_node.right

            if current_node.symbol:
                decoded_data+=current_node.symbol

        return decoded_data