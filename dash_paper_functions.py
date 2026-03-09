from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import numpy as np


@dataclass
class Basics:
    n: int
    infl: int
    type_specimen: str = "layer"
    nl: int = 2
    eta: float = 5e4

    def __post_init__(self) -> None:
        self.n2 = self.infl * self.n
        self.x = np.fft.fftfreq(self.n, d=1 / self.n)
        self.pupil = np.ones((self.n, self.n), dtype=float)
        self.specimen = make_specimen(self.n2, self.type_specimen)


def make_specimen(n2: int, type_specimen: str) -> np.ndarray:
    if type_specimen == "layer":
        return np.ones((n2, n2), dtype=float)
    if type_specimen == "bead":
        specimen = np.zeros((n2, n2), dtype=float)
        specimen[0, 0] = 1.0
        return specimen

    active_fraction = int(type_specimen) / 100.0
    specimen = np.zeros((n2, n2), dtype=float)
    count = int(np.trunc(active_fraction * n2 * n2))
    if count > 0:
        idx = np.random.choice(n2 * n2, size=count, replace=False)
        specimen.reshape(-1)[idx] = 1.0
    return specimen


def scatterer(n2: int) -> np.ndarray:
    return 2 * np.pi * np.random.rand(n2, n2)


def inflate(arr: np.ndarray, factor: int) -> np.ndarray:
    return np.repeat(np.repeat(arr, factor, axis=0), factor, axis=1)


def embed(arr: np.ndarray, target_shape: tuple[int, int]) -> np.ndarray:
    out = arr
    for axis, target in enumerate(target_shape):
        delta = target - out.shape[axis]
        if delta > 0:
            before = int(np.ceil((delta - 1) / 2))
            after = int(np.floor((delta + 1) / 2))
            pad_width = [(0, 0), (0, 0)]
            pad_width[axis] = (before, after)
            out = np.pad(out, pad_width, mode="constant")
        elif delta < 0:
            start = int(np.floor(-delta / 2))
            stop = start + target
            slicer = [slice(None), slice(None)]
            slicer[axis] = slice(start, stop)
            out = out[tuple(slicer)]
    return out


def tpef(
    basics: Basics,
    scat: np.ndarray,
    holo: np.ndarray,
    t_meas: float,
    bg: float = 0.0,
    noise: bool = True,
) -> tuple[float, np.ndarray]:
    field = np.fft.fft2(np.exp(1j * scat) * inflate(basics.pupil * holo, basics.infl)) / basics.n2**2
    if2 = np.abs(basics.specimen * field) ** (basics.nl**2)
    expected = basics.eta**2 * np.sum(if2) * t_meas + bg
    if noise:
        return float(np.random.poisson(expected)), if2
    return float(expected), if2


def get_phase(pmt: np.ndarray, phi_ref: np.ndarray, nl: int = 2) -> complex:
    return np.sum(np.power(pmt, 1.0 / nl) * np.exp(-1j * phi_ref)) / len(phi_ref)


def _phase_modes_for_fft(n: int) -> np.ndarray:
    return np.angle(np.fft.fftn(np.eye(n * n).reshape(n * n, n, n), axes=(1, 2)))


def scatcorr(
    basics: Basics,
    scat: np.ndarray,
    t_meas: float,
    p: int = 3,
    method: str = "IMPACT",
    f: float = 0.25,
    iterations: int = 5,
    update: int = 1,
    bg: int = 0,
) -> tuple[np.ndarray, int, np.ndarray, np.ndarray, np.ndarray]:
    if method in {"DASH", "F-SHARP"}:
        n_modes = basics.n**2
        correction_type = "complex"
        modes = _phase_modes_for_fft(basics.n)
    elif method == "IMPACT":
        n_modes = int(np.sum(basics.pupil))
        correction_type = "complex"
        freq = np.arange(n_modes) / n_modes
        ri, ci = np.nonzero(basics.pupil)
        modes = np.zeros((n_modes, basics.n, basics.n), dtype=float)
        perm = np.random.permutation(n_modes)
        for t_idx in range(n_modes):
            for m_idx in range(n_modes):
                modes[t_idx, ri[perm[m_idx]], ci[perm[m_idx]]] = 2 * np.pi * freq[m_idx] * (t_idx + 1)
    elif method == "CSA":
        n_modes = int(np.sum(basics.pupil))
        correction_type = "phase"
        modes = np.eye(basics.n**2).reshape(basics.n**2, basics.n, basics.n)
    elif method == "PA":
        n_modes = int(np.sum(basics.pupil)) * iterations
        iterations = 1
        correction_type = "phase"
        modes = np.random.randint(0, 2, size=(n_modes, basics.n, basics.n)).astype(float)
    else:
        raise ValueError(f"Unsupported method: {method}")

    idx = np.random.permutation(n_modes)
    if correction_type == "complex":
        c = np.zeros((basics.n, basics.n), dtype=np.complex128)
        holo = np.zeros((p, basics.n, basics.n), dtype=np.complex128)
    else:
        c = np.ones((basics.n, basics.n), dtype=np.complex128)
        holo = np.ones((p, basics.n, basics.n), dtype=np.complex128)

    corr = c.copy()
    c_iter = np.zeros((iterations, basics.n, basics.n), dtype=np.complex128)
    phi_ref = np.arange(p) * (2 * np.pi / p)
    a = np.zeros(n_modes, dtype=np.complex128)
    a_old = a.copy()
    signals: list[float] = []
    gain: list[float] = []
    pmt = np.zeros(p, dtype=float)

    for iteration_idx in range(iterations):
        print(iteration_idx + 1)
        sig = np.zeros(n_modes, dtype=float)

        for step_idx in range(n_modes):
            mode_idx = idx[step_idx]
            a_old[mode_idx] = a[mode_idx]

            if correction_type == "complex":
                refbeam = np.sqrt(1 - f) * np.exp(1j * np.angle(c))

            for p_idx in range(p):
                if correction_type == "complex":
                    holo[p_idx] = np.sqrt(f) * np.exp(1j * (modes[mode_idx] + phi_ref[p_idx])) + refbeam
                    if method in {"F-SHARP", "IMPACT"}:
                        pmt[p_idx] = tpef(basics, scat, holo[p_idx], t_meas, bg=bg)[0]
                    else:
                        pmt[p_idx] = tpef(
                            basics,
                            scat,
                            np.exp(1j * np.angle(holo[p_idx])),
                            t_meas,
                            bg=bg,
                        )[0]
                else:
                    pmt[p_idx] = tpef(
                        basics,
                        scat,
                        c * np.exp(1j * modes[mode_idx] * phi_ref[p_idx]),
                        t_meas,
                        bg=bg,
                    )[0]

            a[mode_idx] = get_phase(pmt, phi_ref, nl=basics.nl)
            sig[step_idx], _ = tpef(basics, scat, np.exp(1j * np.angle(c)), t_meas, noise=False)

            if correction_type == "complex":
                if method in {"F-SHARP", "IMPACT"}:
                    w_old = 1
                else:
                    w_old = 0
                corr += np.conj(a[mode_idx] - w_old * a_old[mode_idx]) * np.exp(1j * modes[mode_idx])
            else:
                corr *= np.exp(-1j * np.angle(a[mode_idx]) * modes[mode_idx])

            if (method == "DASH" or correction_type == "phase") and (((step_idx + 1) % update == 0) or (step_idx + 1 == n_modes)):
                c = corr.copy()

            if method in {"F-SHARP", "IMPACT"} and step_idx + 1 == n_modes:
                c = corr.copy()

        c_iter[iteration_idx] = c
        signals.extend(sig.tolist())
        corrected = tpef(basics, scat, np.exp(1j * np.angle(c)), 1.0)[0]
        baseline = tpef(basics, scat, np.ones((basics.n, basics.n), dtype=np.complex128), 1.0)[0]
        gain.append(corrected / baseline)

    return c_iter, n_modes, np.asarray(signals, dtype=float), modes, np.asarray(gain, dtype=float)


def ga(
    basics: Basics,
    scat: np.ndarray,
    t_meas: float,
    generations: int = 1000,
    n_modes: int = 50,
    mutation_range: tuple[float, float] = (0.1, 0.01),
    lambda_decay: float = 200.0,
    power: int = 3,
    bg: int = 0,
) -> tuple[np.ndarray, np.ndarray]:
    modes = 2 * np.pi * np.random.rand(n_modes, basics.n, basics.n)
    pmt = np.asarray(
        [tpef(basics, scat, np.exp(1j * modes[m_idx]), t_meas, bg=bg)[0] for m_idx in range(n_modes)],
        dtype=float,
    )
    idx = np.argsort(pmt)[::-1]
    kids = np.zeros((n_modes // 2, basics.n, basics.n), dtype=float)
    pmt_kids = np.zeros(n_modes // 2, dtype=float)
    sig = np.zeros(generations, dtype=float)

    for generation_idx in range(generations):
        weights = np.power(pmt[idx] - np.min(pmt), power, dtype=float)
        if float(np.sum(weights)) == 0.0:
            probabilities = None
        else:
            probabilities = weights / np.sum(weights)

        for child_idx in range(n_modes // 2):
            parents = np.random.choice(idx, size=2, replace=False, p=probabilities)
            selector = np.random.randint(0, 2, size=(basics.n, basics.n)).astype(bool)
            kid = modes[parents[0]] * selector + modes[parents[1]] * (~selector)

            current_rate = (mutation_range[0] - mutation_range[1]) * np.exp(-(generation_idx + 1) / lambda_decay) + mutation_range[1]
            mut_count = int(round(current_rate * basics.n**2))
            if mut_count > 0:
                mut_idx = np.random.randint(0, basics.n**2, size=mut_count)
                kid_flat = kid.reshape(-1)
                kid_flat[mut_idx] = 2 * np.pi * np.random.rand(mut_count)
                kid = kid_flat.reshape(basics.n, basics.n)

            kids[child_idx] = kid
            pmt_kids[child_idx] = tpef(basics, scat, np.exp(1j * kid), t_meas, bg=bg)[0]

        replace_idx = idx[n_modes // 2 :]
        modes[replace_idx] = kids
        pmt[replace_idx] = pmt_kids
        idx = np.argsort(pmt)[::-1]
        sig[generation_idx] = tpef(basics, scat, np.exp(1j * modes[idx[0]]), t_meas)[0]

    return sig, modes[idx[0]]


def run(
    basics: Basics,
    method: str,
    generations: int,
    generation_size: int,
    mutation_range: tuple[float, float],
    lambda_decay: float,
    power: int,
    iterations: int,
    cycles: int,
    t_meas: float,
    bg: int,
    f: float,
) -> dict[str, np.ndarray | list[np.ndarray] | float | int]:
    import matplotlib.pyplot as plt

    scatterers = [scatterer(basics.n2) for _ in range(cycles)]
    phase_steps = 3
    update = 1

    if method == "GA":
        ga_results = [
            ga(
                basics,
                scatterers[cycle_idx],
                t_meas,
                generations=generations,
                n_modes=generation_size,
                mutation_range=mutation_range,
                lambda_decay=lambda_decay,
                power=power,
                bg=bg,
            )
            for cycle_idx in range(cycles)
        ]
        sig_sets = np.asarray([result[0] for result in ga_results], dtype=float)
        phases = [result[1] for result in ga_results]

        no_meas = generation_size + generations * (generation_size // 2)
        print("")
        print(f"{1e6 * t_meas} µs pixel dwell time")

        x_axis = generation_size + (np.arange(generations) + 1) * (generation_size // 2)
        yerr = np.std(sig_sets, axis=0) / np.sqrt(cycles) if cycles > 1 else np.zeros(generations)
        plt.figure(2)
        plt.errorbar(x_axis, np.mean(sig_sets, axis=0), yerr=yerr)
        plt.title(f"{method}, {basics.type_specimen} sample, N = {generation_size} / {basics.n2**2}")
        plt.xlabel("meas. no.")
        plt.ylabel("photons per measurement")

        phi = [phases[0]]
        signals = sig_sets[0]
    else:
        corr_results = [
            scatcorr(
                basics,
                scatterers[cycle_idx],
                t_meas,
                p=phase_steps,
                method=method,
                f=f,
                iterations=iterations,
                update=update,
                bg=bg,
            )
            for cycle_idx in range(cycles)
        ]

        c_iter_sets, _, signal_sets, _, gain_sets = zip(*corr_results)
        n_modes = corr_results[0][1]
        signals_matrix = np.asarray(signal_sets, dtype=float)
        no_meas = len(signal_sets[0])

        print("")
        print(f"{1e6 * t_meas} µs pixel dwell time")
        print(f"{n_modes} out of {basics.n2**2} modes corrected")
        print(f"{no_meas} measurements in total")
        print(f"{np.round(np.sum(signal_sets[0]), 3)} photons collected ")
        print(f"{bg} photons / sec. background")
        print(f"{np.round(np.min(signal_sets[0]))} photons = min signal (mean over all phase steps)")
        print(f"{np.round(np.max(signal_sets[0]))} photons = max signal")
        print("")

        x_axis = np.arange(1, phase_steps * no_meas + 1, phase_steps)
        yerr = np.std(signals_matrix, axis=0) / np.sqrt(cycles) if cycles > 1 else np.zeros(no_meas)
        plt.figure(2)
        plt.errorbar(x_axis, np.mean(signals_matrix, axis=0), yerr=yerr)
        plt.title(f"{method}, sample = {basics.type_specimen}, N = {n_modes} / {basics.n2**2}, bg = {bg} /s")
        plt.xlabel("meas. no.")
        plt.ylabel("photons per measurement")

        phi = [np.angle(c_iter_sets[0][-1])]
        signals = signal_sets[0]

    i_corr = np.sqrt(tpef(basics, scatterers[0], np.exp(1j * phi[0]), t_meas, noise=False)[1])
    i_scat = np.sqrt(tpef(basics, scatterers[0], np.ones((basics.n, basics.n), dtype=np.complex128), t_meas, noise=False)[1])

    plt.figure(1)
    plt.clf()
    plt.imshow(np.fft.ifftshift(i_corr), cmap="gray")
    plt.title("corrected irradiance")
    plt.colorbar()

    plt.figure(5)
    plt.clf()
    plt.imshow(np.fft.ifftshift(i_scat), cmap="gray")
    plt.title("scattered irradiance")
    plt.colorbar()

    return {
        "corrected_irradiance": i_corr,
        "scattered_irradiance": i_scat,
        "signals": np.asarray(signals, dtype=float),
        "phi": phi,
    }
