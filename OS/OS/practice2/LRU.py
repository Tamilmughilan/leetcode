from collections import deque

def lru(page_frames, pages):

    frames = deque()
    memory_state = []
    summary = {'page_faults':0,'page_hits':0}
    page_faults = 0
    page_hits = 0

    for page in pages:
        status = ''
        if page not in frames:
            if len(frames) < page_frames:
                frames.append(page)
            else:
                frames.popleft()
                frames.append(page)
                
            page_faults += 1
            status = 'Faults'

        else:
            frames.remove(page)
            frames.append(page)
            page_hits += 1
            status = 'Hits'

        memory_state.append((list(frames),status))

    summary['page_faults'] = page_faults
    summary['page_hits'] = page_hits

    return memory_state, summary
    
    

def print_table(memory_state, summary):

    print(f"{'Page Req':<10}{'Memory State':<30}{'Status'}")
    for i, (state,status) in enumerate(memory_state):

        state_str = str(state)
        print(f"{i+1:<10}{state_str:<30}{status}")

    print("\nSummary")
    total_req = len(memory_state)
    hit_ratio = summary['page_hits'] / total_req
    fault_ratio = summary['page_faults'] / total_req
    print(f"Total Page Faults: {summary['page_faults']}")
    print(f"Total Page Hits: {summary['page_hits']}") 
    print(f"Hit Ratio: {hit_ratio:.2f}")
    print(f"Fault Ratio: {fault_ratio:.2f}")


if __name__ == "__main__":

    page_frames = 3
    pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3]
    memory_state, summary = lru(page_frames, pages)
    print_table(memory_state, summary)
