def fifo(page_frames, pages):

    frames = []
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
                frames.pop(0)
                frames.append(page)
            page_faults += 1
            status = 'Fault'

        else:
            page_hits += 1
            status = 'Hits'

        memory_state.append((list(frames),status))
    summary['page_faults'] = page_faults
    summary['page_hits'] = page_hits

    return memory_state,summary

def print_table(memory_state, summary):

    print(f"{'Page req':<10}{'Memory state':<30}{'Status'}")

    for i, (state,status) in enumerate(memory_state):
        state_str = str(state)
        print(f"{i+1:<10}{state_str:<30}{status}")

    print("\nSummary")

    total_req = len(memory_state)
    hit_ratio = summary['page_hits']/total_req
    fault_ratio = summary['page_faults']/total_req
    print(f"Hit ratio : {hit_ratio}")
    print(f"fault_ratio : {fault_ratio}")
    print(f"Total page hits : {summary['page_hits']}")
    print(f"Total page faults : {summary['page_faults']}")
        

if __name__ == "__main__":

    page_frames = 3
    pages = [7, 0, 1, 0, 2, 3, 0, 4, 2, 3]

    memory_state, summary = fifo(page_frames, pages)
    print_table(memory_state, summary)
