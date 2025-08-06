
def lru(page_frames, pages):

    memory_state = []
    frames = []
    faults = 0
    hits = 0
    summary = {'faults':0,'hits':0}

    for i in range(len(pages)):
        page = pages[i]
        status = ''

        if page not in frames:

            if len(frames) < page_frames:
                frames.append(page)

            else:
                farthest = -1
                replace_ind = -1

                for j in range(len(frames)):
                    try:
                        next_use = pages.index(frames[j], i+1)
                    except ValueError:
                        next_use = float('inf')

                    if next_use > farthest:
                        farthest = next_use
                        replace_ind = j
                        
                frames[replace_ind] = page

            faults += 1
            status = 'fault'

        else:
            hits += 1
            status = 'hit'

        memory_state.append((list(frames),status))
    summary['hits'] = hits
    summary['faults'] = faults    

    return memory_state, summary

def print_table(memory_state, summary):

    print(f"{'Page Req':<10}{'Memory State':<30}{'Status'}")
    for i, (state,status) in enumerate(memory_state):

        state_str = str(state)
        print(f"{i+1:<10}{state_str:<30}{status}")

    total_req = len(memory_state)
    hit_ratio = summary['hits'] / total_req
    fault_ratio = summary['faults'] / total_req
    print(f"Total Page Faults: {summary['faults']}")
    print(f"Total Page Hits: {summary['hits']}") 
    print(f"Hit Ratio: {hit_ratio:.2f}")
    print(f"Fault Ratio: {fault_ratio:.2f}")
        

    

if __name__ == "__main__":

    page_frames = 3
    pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3]
    memory_state, summary = lru(page_frames, pages)
    print_table(memory_state, summary)
