# AGENT-006 CLI agent evidence (photo_crop.py agent, dry-run)
- status: OK, version 1.2, folder opened (8 photos)
- set_format 10x15, set_mode crop, set_print_options A4 multi borderless
- set_copies photo=7 copies=2
- set_adjust photo=3 bright=35 gamma=1.4 contrast=10 sat=5 (manual)
- set_crop photo=2 cx=0.64 cy=0.50 scale=0.75 (manual, to keep off-center face in frame)
- plan_print: 8 sheets, 10x15 on A4, photo_dpi includes 06_portrait_lowres.jpg=100 dpi
- preflight: ready=false, error low_resolution_critical (<100 dpi) for 06_portrait_lowres.jpg
- render_sheet index=0 -> sheet_001.png
- print dry_run=true allow_low_res=true -> dry_run true, sheets_to_print=8, warning low_resolution_critical reported
