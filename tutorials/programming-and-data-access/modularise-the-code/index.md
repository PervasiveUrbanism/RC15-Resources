# Python Functions and Modules

Part of **RC15 Resources**, the permanent tutorial library for Pervasive Urbanism.

**Software:** Python 3 and Jupyter Notebook  
**Format:** Short notebook with supporting Python files  
**Prerequisites:** Basic Python syntax; no additional Python packages required for the current notebook  
**Editorial status:** Revision completed; clean-environment execution was not part of the editorial review.  
**Original collection:** Xtra 01 - Modularise the code
**Verification status (14 November 2026):** Verified in practice, as confirmed by the resource maintainer. This status records prior practical use, not a new independent execution test; exact software versions and the scope of any remaining checks have not been supplied.

[Browse this topic](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/programming-and-data-access/README.md) | [Library home](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/README.md)

## What you will learn

As code becomes longer, it helps to keep reusable functions in separate files, called **modules**. A notebook can import those functions instead of duplicating them. A related organisational question is how to provide **passwords and API keys** to a program without publishing them.

[Open the notebook — Python Functions and Modules](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/programming-and-data-access/modularise-the-code/Xtra%20-%20Modularise%20the%20code.ipynb). Work through two short parts:

1. Import and run the functions in [`functions.py`](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/programming-and-data-access/modularise-the-code/functions.py), then modify one function and see what happens after restarting the kernel.
2. Inspect the **dummy** credential examples in [`Passwords.py`](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/programming-and-data-access/modularise-the-code/Passwords.py) and [`passwords.csv`](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/programming-and-data-access/modularise-the-code/passwords.csv), then learn why separate files are **not automatically secure**. Practise reading a fictional configuration value from an environment variable without printing it.

The accompanying [`.gitignore`](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/programming-and-data-access/modularise-the-code/.gitignore) demonstrates how to exclude **new, untracked** private configuration files and notebook caches from Git. It does not remove files that are already tracked or erase them from Git history.

**Important:** All included credential values are placeholders. Never substitute actual passwords or API keys into these tracked example files, or save real credentials in a shared notebook's output. The notebook uses only Python's standard library and the supplied helper files.

**Optional fresh-environment check:** The maintainer has confirmed practical verification. A separate clean-install check could still confirm imports, module reloading and the environment-variable demonstration for future students. See the [editorial backlog](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/EDITORIAL_BACKLOG.md).


---

[View original on GitHub](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/programming-and-data-access/modularise-the-code/README.md)
