#!/usr/bin/env python3
"""
Git Usage Refresher PDF Generator
Generates a comprehensive Git cheat sheet and reference guide in PDF format
using the Vagrant Windows 11 project as practical examples.
"""

from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

def create_git_refresher_pdf(filename="git_refresher.pdf"):
    """Create a comprehensive Git refresher PDF"""
    
    doc = SimpleDocTemplate(filename, pagesize=letter,
                          rightMargin=0.5*inch, leftMargin=0.5*inch,
                          topMargin=0.75*inch, bottomMargin=0.75*inch)
    
    elements = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1f4788'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2e5f9e'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=11,
        textColor=colors.HexColor('#404040'),
        spaceAfter=8,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=10,
        alignment=TA_JUSTIFY,
        spaceAfter=8
    )
    
    code_style = ParagraphStyle(
        'Code',
        parent=styles['BodyText'],
        fontSize=9,
        fontName='Courier',
        leftIndent=20,
        rightIndent=20,
        spaceAfter=6,
        textColor=colors.HexColor('#d63384')
    )
    
    # TITLE PAGE
    elements.append(Paragraph("Git Usage Refresher", title_style))
    elements.append(Spacer(1, 0.3*inch))
    elements.append(Paragraph("A Practical Guide with Real-World Examples", styles['Heading3']))
    elements.append(Spacer(1, 0.2*inch))
    elements.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y')}", styles['Normal']))
    elements.append(Spacer(1, 0.1*inch))
    elements.append(Paragraph("Reference Project: Vagrant Windows 11 Setup with Ansible", styles['Normal']))
    elements.append(Spacer(1, 0.5*inch))
    
    elements.append(Paragraph("Table of Contents", heading_style))
    toc_items = [
        "1. Git Basics & Setup",
        "2. Creating & Cloning Repositories",
        "3. Making Changes (Add, Commit)",
        "4. Viewing History & Changes",
        "5. Branching & Switching",
        "6. Merging & Conflict Resolution",
        "7. Remote Repositories (Push/Pull)",
        "8. Undoing Changes",
        "9. Tagging & Releases",
        "10. Collaboration Workflows",
        "11. Advanced Git Commands",
        "12. Common Git Workflows for This Project"
    ]
    
    for item in toc_items:
        elements.append(Paragraph(item, body_style))
    
    elements.append(PageBreak())
    
    # SECTION 1: GIT BASICS & SETUP
    elements.append(Paragraph("1. Git Basics & Setup", heading_style))
    elements.append(Paragraph("Initial Configuration", subheading_style))
    elements.append(Paragraph(
        "Before using Git, configure your identity. This information will be associated with all commits:",
        body_style
    ))
    
    setup_commands = [
        ("git config --global user.name \"Your Full Name\"", "Set your name globally"),
        ("git config --global user.email \"your.email@example.com\"", "Set your email globally"),
        ("git config --global core.editor \"nano\"", "Set default text editor"),
        ("git config --list", "View all configuration settings"),
        ("git config user.name", "View specific configuration"),
    ]
    
    for cmd, desc in setup_commands:
        elements.append(Paragraph(f"<b>{cmd}</b>", code_style))
        elements.append(Paragraph(f"<i>{desc}</i>", body_style))
        elements.append(Spacer(1, 0.08*inch))
    
    elements.append(Spacer(1, 0.2*inch))
    
    # SECTION 2: CREATING & CLONING
    elements.append(Paragraph("2. Creating & Cloning Repositories", heading_style))
    elements.append(Paragraph("Starting a New Repository", subheading_style))
    
    create_commands = [
        ("git init", "Initialize a new Git repository in the current directory"),
        ("git init project-name", "Create a new directory and initialize it"),
        ("git clone <url>", "Clone an existing repository"),
        ("git clone <url> custom-folder", "Clone into a custom folder name"),
    ]
    
    for cmd, desc in create_commands:
        elements.append(Paragraph(f"<b>{cmd}</b>", code_style))
        elements.append(Paragraph(f"<i>{desc}</i>", body_style))
        elements.append(Spacer(1, 0.08*inch))
    
    elements.append(Spacer(1, 0.2*inch))
    
    # SECTION 3: MAKING CHANGES
    elements.append(Paragraph("3. Making Changes: Add & Commit", heading_style))
    elements.append(Paragraph("The Commit Workflow", subheading_style))
    elements.append(Paragraph(
        "Git's workflow has three stages: (1) Modify files, (2) Stage changes with <i>add</i>, (3) Record with <i>commit</i>.",
        body_style
    ))
    
    change_commands = [
        ("git status", "See which files have been modified and their status"),
        ("git add filename.txt", "Stage a specific file for commit"),
        ("git add .", "Stage all modified files"),
        ("git add -p", "Interactively choose which changes to stage"),
        ("git commit -m \"message\"", "Commit staged changes with a message"),
        ("git commit -am \"message\"", "Stage tracked files and commit in one command"),
    ]
    
    for cmd, desc in change_commands:
        elements.append(Paragraph(f"<b>{cmd}</b>", code_style))
        elements.append(Paragraph(f"<i>{desc}</i>", body_style))
        elements.append(Spacer(1, 0.08*inch))
    
    elements.append(Spacer(1, 0.2*inch))
    
    # SECTION 4: VIEWING HISTORY
    elements.append(Paragraph("4. Viewing History & Changes", heading_style))
    
    history_commands = [
        ("git log", "Show commit history"),
        ("git log --oneline", "Show concise commit history"),
        ("git log --oneline -10", "Show last 10 commits"),
        ("git log --author=\"name\"", "Filter commits by author"),
        ("git log --since=\"2 weeks ago\"", "Show commits from the last 2 weeks"),
        ("git diff", "Show unstaged changes"),
        ("git diff --staged", "Show staged changes"),
        ("git diff HEAD~1", "Show changes from the previous commit"),
        ("git show commit-hash", "Show details of a specific commit"),
    ]
    
    for cmd, desc in history_commands:
        elements.append(Paragraph(f"<b>{cmd}</b>", code_style))
        elements.append(Paragraph(f"<i>{desc}</i>", body_style))
        elements.append(Spacer(1, 0.08*inch))
    
    elements.append(PageBreak())
    
    # SECTION 5: BRANCHING
    elements.append(Paragraph("5. Branching & Switching", heading_style))
    elements.append(Paragraph("Why Use Branches?", subheading_style))
    elements.append(Paragraph(
        "Branches allow you to work on features independently. For example, you might create a branch to add Docker support to the Vagrant setup.",
        body_style
    ))
    
    branch_commands = [
        ("git branch", "List local branches"),
        ("git branch -a", "List all branches (local and remote)"),
        ("git branch feature-name", "Create a new branch"),
        ("git checkout feature-name", "Switch to a branch"),
        ("git checkout -b feature-name", "Create and switch to a new branch"),
        ("git branch -d feature-name", "Delete a branch (safe delete)"),
        ("git branch -D feature-name", "Force delete a branch"),
    ]
    
    for cmd, desc in branch_commands:
        elements.append(Paragraph(f"<b>{cmd}</b>", code_style))
        elements.append(Paragraph(f"<i>{desc}</i>", body_style))
        elements.append(Spacer(1, 0.08*inch))
    
    elements.append(Spacer(1, 0.2*inch))
    
    # SECTION 6: MERGING
    elements.append(Paragraph("6. Merging & Conflict Resolution", heading_style))
    
    merge_commands = [
        ("git merge branch-name", "Merge a branch into the current branch"),
        ("git merge --no-ff branch-name", "Merge with a merge commit (preserves history)"),
        ("git merge --squash branch-name", "Squash all commits and merge"),
        ("git merge --abort", "Cancel an in-progress merge"),
    ]
    
    for cmd, desc in merge_commands:
        elements.append(Paragraph(f"<b>{cmd}</b>", code_style))
        elements.append(Paragraph(f"<i>{desc}</i>", body_style))
        elements.append(Spacer(1, 0.08*inch))
    
    elements.append(Paragraph("Resolving Merge Conflicts", subheading_style))
    elements.append(Paragraph(
        "When both branches modify the same lines, Git marks the conflict. You must manually resolve it.",
        body_style
    ))
    
    elements.append(PageBreak())
    
    # SECTION 7: REMOTE REPOSITORIES
    elements.append(Paragraph("7. Remote Repositories: Push & Pull", heading_style))
    
    remote_commands = [
        ("git remote", "List configured remote repositories"),
        ("git remote -v", "List remotes with URLs"),
        ("git remote add origin <url>", "Add a new remote"),
        ("git push origin main", "Push your branch to the remote"),
        ("git push origin --all", "Push all branches"),
        ("git pull origin main", "Fetch and merge remote changes"),
        ("git fetch origin", "Fetch updates without merging"),
    ]
    
    for cmd, desc in remote_commands:
        elements.append(Paragraph(f"<b>{cmd}</b>", code_style))
        elements.append(Paragraph(f"<i>{desc}</i>", body_style))
        elements.append(Spacer(1, 0.08*inch))
    
    elements.append(Spacer(1, 0.2*inch))
    
    # SECTION 8: UNDOING CHANGES
    elements.append(Paragraph("8. Undoing Changes", heading_style))
    
    undo_commands = [
        ("git restore filename", "Discard changes in working directory"),
        ("git restore --staged filename", "Unstage a file"),
        ("git reset HEAD~1", "Undo last commit (keep changes)"),
        ("git reset --soft HEAD~1", "Undo last commit, keep changes staged"),
        ("git reset --hard HEAD~1", "Undo last commit, discard changes"),
        ("git revert commit-hash", "Create a new commit that undoes changes"),
        ("git clean -fd", "Remove untracked files and directories"),
    ]
    
    for cmd, desc in undo_commands:
        elements.append(Paragraph(f"<b>{cmd}</b>", code_style))
        elements.append(Paragraph(f"<i>{desc}</i>", body_style))
        elements.append(Spacer(1, 0.08*inch))
    
    elements.append(PageBreak())
    
    # QUICK REFERENCE CHEAT SHEET
    elements.append(Paragraph("Quick Reference Cheat Sheet", heading_style))
    elements.append(Paragraph("Most Used Commands", subheading_style))
    
    cheat_data = [
        ["Task", "Command"],
        ["Check status", "git status"],
        ["See changes", "git diff"],
        ["Stage files", "git add ."],
        ["Commit", "git commit -m \"message\""],
        ["View history", "git log --oneline"],
        ["Create branch", "git checkout -b branch-name"],
        ["Switch branch", "git checkout branch-name"],
        ["Merge branch", "git merge branch-name"],
        ["Push changes", "git push origin main"],
        ["Pull changes", "git pull origin main"],
        ["Undo changes", "git restore filename"],
        ["Undo commit", "git reset --soft HEAD~1"],
    ]
    
    cheat_table = Table(cheat_data, colWidths=[2.5*inch, 3.5*inch])
    cheat_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2e5f9e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Courier'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
    ]))
    elements.append(cheat_table)
    
    elements.append(Spacer(1, 0.3*inch))
    
    # PRO TIPS
    elements.append(Paragraph("Pro Tips & Tricks", heading_style))
    
    tips = [
        ("<b>Use .gitignore:</b> Create a .gitignore file to exclude files",
         "This keeps your repo clean and doesn't track files you don't need."),
        
        ("<b>Write good commit messages:</b> Use present tense and be descriptive",
         "Bad: 'fixed stuff'. Good: 'Fix WinRM timeout issue in Vagrant config'"),
        
        ("<b>Commit early, commit often:</b> Small commits are easier to review and debug",
         "If you need to undo something, you can do it more precisely."),
        
        ("<b>Pull before push:</b> Always git pull before git push",
         "This prevents conflicts and keeps your work integrated with the team."),
    ]
    
    for tip_title, tip_desc in tips:
        elements.append(Paragraph(tip_title, subheading_style))
        elements.append(Paragraph(tip_desc, body_style))
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(Spacer(1, 0.3*inch))
    
    # FOOTER
    elements.append(Paragraph(
        f"<i>This Git refresher was created with the Vagrant Windows 11 setup project as a reference. Generated on {datetime.now().strftime('%B %d, %Y at %H:%M')}.</i>",
        styles['Normal']
    ))
    
    doc.build(elements)
    print(f"✅ Git refresher PDF created: {filename}")
    return filename

if __name__ == "__main__":
    create_git_refresher_pdf()