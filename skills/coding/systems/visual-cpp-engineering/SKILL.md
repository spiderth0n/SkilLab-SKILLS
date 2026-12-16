---
name: visual-cpp-engineering
description: 'Builds and debugs Windows C++ with Microsoft Visual C++ (MSVC): Visual Studio and CMake projects, Win32 and COM APIs, MFC or ATL, Unicode strings, RAII, warnings as errors, and debugging with the VS debugger, AddressSanitizer and crash dumps. Use when the user works on C++ code built with MSVC or Visual Studio on Windows.'
license: MIT
metadata:
  version: 1.0.0
  tags: coding, systems, cpp, msvc, windows, win32
  tier: coding
  category: systems
  origin: original
---

# Visual C++ Engineering

> Systems languages (C, C++, Rust, Go) skill. Original work in SkilLab-SKILLS, MIT licence. Flagship template: copy its structure when writing new skills.

## When to use

- Use when the user works on C++ built with MSVC or Visual Studio on Windows.
- Not for: requests outside systems languages (c, c++, rust, go). Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Identify the toolset (v143, v142), C++ standard (/std:c++20), build system (MSBuild .vcxproj or CMake) and target (x64, ARM64).
2. Read the code and the build settings that matter (runtime library /MD or /MT, character set, warning level).
3. Write modern C++ with RAII wrappers for Win32 handles and COM pointers; use wide-character APIs consistently.
4. Build with /W4 /permissive- and, for debugging, /fsanitize=address; fix warnings rather than suppressing them.
5. Give exact build and test commands (cmake --build, msbuild, ctest) and how to debug.
6. Summarise changes, verification and next options.

## Expert guidance

### MSVC essentials

| Topic | Guidance |
| --- | --- |
| Standard | /std:c++20 (or c++latest when needed); /permissive- for conformance |
| Warnings | /W4 /WX in CI; fix C4996 by using safe functions, not by disabling it |
| Runtime | /MD (DLL CRT) by default; all linked libraries must agree |
| Strings | UNICODE builds: std::wstring, the W-suffixed Win32 APIs, MultiByteToWideChar for UTF-8 |
| Errors | Check every Win32 return; GetLastError() right after the failing call; HRESULT with SUCCEEDED/FAILED |
| Ownership | std::unique_ptr with custom deleters, wil::unique_handle or CComPtr / Microsoft::WRL::ComPtr |

### RAII for handles

~~~cpp
struct HandleCloser { void operator()(HANDLE h) const noexcept { if (h && h != INVALID_HANDLE_VALUE) ::CloseHandle(h); } };
using unique_handle = std::unique_ptr<std::remove_pointer_t<HANDLE>, HandleCloser>;

unique_handle open_file(const std::wstring& path) {
    HANDLE h = ::CreateFileW(path.c_str(), GENERIC_READ, FILE_SHARE_READ, nullptr, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, nullptr);
    if (h == INVALID_HANDLE_VALUE) throw std::system_error(::GetLastError(), std::system_category(), "CreateFileW");
    return unique_handle{h};
}
~~~

### CMake on MSVC

~~~cmake
cmake_minimum_required(VERSION 3.25)
project(app CXX)
set(CMAKE_CXX_STANDARD 20)
add_executable(app src/main.cpp)
if(MSVC)
  target_compile_options(app PRIVATE /W4 /WX /permissive- /utf-8)
endif()
~~~

Build: cmake -S . -B build -G "Visual Studio 17 2022" -A x64 && cmake --build build --config Release

### Debugging

- Crashes: enable /Zi and keep PDBs; open the .dmp in Visual Studio or WinDbg (!analyze -v).
- Memory errors: build with /fsanitize=address and run under the debugger.
- Leaks: _CrtSetDbgFlag with _CRTDBG_LEAK_CHECK_DF in Debug builds.

### Edge cases

- Mixing /MT and /MD libraries causes LNK2038 mismatches; rebuild the dependency or switch runtime.
- MFC apps: keep UI work on the UI thread; use PostMessage from workers.
- Cross-platform code: isolate Windows APIs behind an interface and test the portable core with GoogleTest or Catch2.

## Failure modes this skill guards against

- **resource-leak**: Win32 handles or COM pointers leak on error paths. Wrap every handle in RAII and test the failure branches.
- **runtime-mismatch**: Libraries built with different CRT settings cause link errors or crashes. Check /MD vs /MT across all targets before changing code.
- **encoding-bugs**: ANSI and wide APIs are mixed, corrupting non-ASCII paths. Use W-suffixed APIs and convert UTF-8 explicitly.
- **untested-code**: Code is delivered without a build or test command. Give exact cmake/msbuild and ctest commands and what was run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.

## Example output

The response follows this shape:

~~~text
Summary: Replaced raw CreateFileW handles with an RAII wrapper, fixed a handle leak on the error path, and the build is clean at /W4 /WX.
Code: unique_handle wrapper in src/win/handle.h; open_file now throws std::system_error with GetLastError().
Verification:
- cmake -S . -B build -G "Visual Studio 17 2022" -A x64
- cmake --build build --config Debug && ctest --test-dir build -C Debug  (12 tests passed)
Assumptions: the project builds with the v143 toolset and Unicode enabled.
Next options:
1. Add an AddressSanitizer build configuration
2. Wrap the COM calls with ComPtr
3. Add GoogleTest cases for the error paths
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
