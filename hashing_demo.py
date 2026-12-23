import hashlib
import json
from copy import deepcopy


def sha256(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def block_hash(block):
    payload = {k: v for k, v in block.items() if k != 'hash'}
    encoded = json.dumps(payload, sort_keys=True, separators=(',', ':'))
    return sha256(encoded)


def mine(index, data, previous_hash, difficulty=3):
    block = {'index': index, 'data': data,
             'previous_hash': previous_hash, 'nonce': 0}
    while True:
        digest = block_hash(block)
        if digest.startswith('0' * difficulty):
            block['hash'] = digest
            return block
        block['nonce'] += 1


def validate(chain, difficulty=3):
    if not chain:
        return False
    previous = '0' * 64
    for index, block in enumerate(chain):
        if block['index'] != index:
            return False
        if block['previous_hash'] != previous:
            return False
        if block['hash'] != block_hash(block):
            return False
        if not block['hash'].startswith('0' * difficulty):
            return False
        previous = block['hash']
    return True


if __name__ == '__main__':
    first, second = sha256('Blockchain'), sha256('blockchain')
    changed = (int(first, 16) ^ int(second, 16)).bit_count()
    print('HASHING EXPERIMENT')
    print('Blockchain:', first)
    print('blockchain:', second)
    print('Changed bits:', changed, '/ 256')
    print('Repeated input matches:', first == sha256('Blockchain'))
    chain = []
    for data in ['Genesis', 'Alice pays Bob 10', 'Bob pays Carol 5']:
        previous = chain[-1]['hash'] if chain else '0' * 64
        chain.append(mine(len(chain), data, previous))
    print('\nMINED BLOCKS')
    for block in chain:
        print('Block', block['index'], '| nonce:', block['nonce'])
        print(block['hash'])
    print('Original chain valid:', validate(chain))
    edited = deepcopy(chain)
    edited[1]['data'] = 'Alice pays Bob 100'
    print('\nTAMPER TESTS')
    print('Edited data valid:', validate(edited))
    edited[1]['hash'] = block_hash(edited[1])
    print('Rehashed edited block valid:', validate(edited))
    edited[1] = mine(1, edited[1]['data'], edited[0]['hash'])
    print('Remined middle block valid:', validate(edited))
    edited[2] = mine(2, edited[2]['data'], edited[1]['hash'])
    print('Rebuilt suffix valid locally:', validate(edited))
    print('Changed tip:', edited[-1]['hash'] != chain[-1]['hash'])
