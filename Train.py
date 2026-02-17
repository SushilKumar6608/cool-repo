# --- SENSITIVITY ANALYSIS: CLEANED MILESTONE CYCLES ---

# 1. Re-identify the Start Event (ID 27) indices on the CLEANED data
indices_27 = df.index[df['id'] == 27].tolist()

milestones = [0.1, 0.2, 0.3, 0.4, 0.5]

print(f"\n🔍 Generating {len(milestones)} clean milestone graphs (Scale 0-30)...")

for target in milestones:
    best_match_idx = -1
    best_match_error = 1.0
    
    # Find the 27-to-27 cycle closest to the target score
    for i in range(len(indices_27) - 1):
        s_idx = indices_27[i]
        e_idx = indices_27[i+1]
        
        # Filter for realistic cycle lengths (between 4 and 60 events)
        if 4 < (e_idx - s_idx) < 60:
            avg_s = scores_np[s_idx:e_idx].mean()
            error = abs(avg_s - target)
            
            if error < best_match_error:
                best_match_error = error
                best_match_idx = i
                
    if best_match_idx != -1:
        s_idx = indices_27[best_match_idx]
        e_idx = indices_27[best_match_idx+1]
        m_df = df.iloc[s_idx:e_idx+1].copy()
        m_df['anomaly_score'] = scores_np[s_idx:e_idx+1]
        actual_avg = m_df['anomaly_score'].mean()

        # --- THE CLEAN FRAME PLOT ---
        plt.figure(figsize=(10, 5))
        ax1 = plt.gca()
        
        # Blue Line: Event ID (Strictly contained 0-30)
        ax1.step(m_df['timestamp'], m_df['id'], where='post', 
                 color='tab:blue', marker='o', markersize=6, 
                 label='Event Flow', linewidth=2)
        
        ax1.set_ylabel('Event ID (Door States)', color='tab:blue', fontsize=12)
        ax1.set_ylim(0, 30)  # Keeps the blue line perfectly inside the frame
        ax1.set_yticks(range(0, 31, 5)) 

        # Red Area: Anomaly Score
        ax2 = ax1.twinx()
        ax2.fill_between(m_df['timestamp'], m_df['anomaly_score'], color='tab:red', alpha=0.2)
        ax2.set_ylabel('AI Anomaly Score', color='tab:red', fontsize=12)
        ax2.set_ylim(0, 1.1)
        
        plt.title(f"Target Score: {target} | Actual Avg: {actual_avg:.3f}\nCycle Start: {df['timestamp'].iloc[s_idx]}", fontsize=13)
        plt.grid(axis='y', linestyle='--', alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        filename = f'cycle_milestone_{target}_final.png'
        plt.savefig(filename, dpi=300)
        plt.close()
        
        print(f"✅ Generated {filename} | IDs: {m_df['id'].tolist()}")