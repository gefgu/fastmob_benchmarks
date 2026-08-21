\section{Related Works: Libraries for movement data}

Due to the importance of research in human mobility, transportation, and animal behavioral research, a fragmented ecosystem of movement-data libraries has developed across Python, R, C++, and SQL, each built around its own trajectory data model and its own performance trade-offs -- leaving practitioners to either accept a single library's coverage gaps or stitch several incompatible libraries together. Based on one of these libraries' overview \cite{TrackintelMartin2023}, we surveyed 20 such libraries and selected 10 for direct, hands-on comparison (\textit{italicized} in Table~\ref{tab:related-works-comparison}): each has a reproducible benchmark environment in our companion repository with a verified install and an automatically generated API-coverage inventory, so every capability claim about them here is checked against running code, not documentation. The remaining 10 -- spanning animal-tracking toolkits, GIS/database platforms, and clinical gait-mobility software -- were not locally installed; their entries are sourced and cited individually instead, with links to the specific documentation, source, or paper passage behind each claim (see \texttt{libraries\_source.md} and \texttt{libraries\_features.md} in the companion repository, including the claims we could \emph{not} verify and left unfilled rather than guessed at).

Table~\ref{tab:related-works-comparison} compares these libraries on what movement data they target (individual vs.\ collective; human, animal, and/or object), how documented and tested they are, and -- most relevant to this paper -- how they perform computationally (multi-threading, SIMD, memory efficiency) and how far they reach into two capabilities most of this ecosystem treats as out of scope: road-network-aware routing and social-network analysis of co-movement. Real multi-threading proves the exception rather than the rule: PTRAIL and HuMobi parallelize across multiple core modules, several others (Trackintel, PyMove) parallelize only a single narrow utility, and the rest show no evidence of it in their installed source. Road-awareness is rarer still -- of all 20 libraries, only a commercial GIS platform (ArcGIS Pro's Network Analyst) and a thin R wrapper around external routing services (stplanr, via OSRM/dodgr/Google) offer genuine road-network routing -- and social-network analysis of mobility data appears in none of them. This is the gap Fastkit-Mobility closes: road-aware routing via an in-process Rust contraction-hierarchy engine (not a call-out to an external service), social/co-presence network analysis, and the individual and collective mobility measures already established in the literature, unified under one high-performance, dataframe-agnostic library.

\begin{table*}[htbp]
\centering
\caption{Comparison of movement data libraries adapted from TrackIntel\cite{TrackintelMartin2023}, focusing on documentation, testing, analysis target, and computational performance. ($\checkmark$ / $\sim$ / x : available / partially available / not available, - : data not provided). \textbf{Abbreviations:} \textbf{PL}: Programming language; \textbf{DS}: Documentation score; \textbf{TC}: Test coverage (* / **: not reported but low / high); \textbf{I/C}: individual (I) / collective (C); \textbf{H/A/O}: human (H), animal (A) and/or object (O); \textbf{MT}: Multi-threaded; \textbf{SO}: SIMD Optimized; \textbf{ME}: Memory Efficient; \textbf{SNA}: Social network analysis; \textbf{RA}: Road-aware; \textbf{TS}: Trajectory statistics (- / + / ++ : none / basic / rich); \textbf{DFB}: Dataframe-backend (pandas, others). In \textit{italic} are the libraries that were directly, locally benchmarked (see companion repository); the remaining rows are sourced individually -- see \texttt{libraries\_source.md} and \texttt{libraries\_features.md}. \textbf{MT/SO/ME/SNA/RA} verdicts for the italic libraries come from inspecting each library's actual installed source for parallelism/threading primitives, not from its marketing copy; \textbf{-} means we found no evidence either way (not "confirmed absent"), which we chose over guessing given this table's use in a comparative claim.
\gustavoc{Maybe add the number of functions that each library have}
}
\vspace{0.2cm}
\resizebox{\textwidth}{!}{%
\begin{tabular}{l | l | c c c c c c c c c c c c}
\toprule
\textbf{Package name} & \textbf{Focus} & \textbf{PL} & \textbf{DS} & \textbf{TC} & \textbf{I/C} & \textbf{H/A/O} & \textbf{MT} & \textbf{SO} & \textbf{ME} & \textbf{SNA} & \textbf{RA} & \textbf{TS} & \textbf{DFB} \\
\midrule

\textit{Trackintel} \cite{TrackintelMartin2023} & Human mobility analysis & P & 6 & 98\% & I & H & $\sim$ & x & - & x & x & + & - \\
\hline
\textit{Scikit-mobility} \cite{ScikitMobility} & Human mobility analysis & P & 5 & ** & I & H & x & x & - & x & x & ++ & - \\
\hline
\textit{Movingpandas} \cite{movingPandas} & Movement data analysis & P & 6 & 96\% & I & H/A/O & x & x & - & x & x & ++ & - \\
\hline
\textit{PyMove} \cite{PyMove1,PyMove2} & Querying and visualizing trajectories & P & 5 & 85\% & I & H/A/O & $\sim$ & x & - & x & x & + & - \\
\hline
MovinPy & Mobility data analysis & P & 3 & 0 & I & H & - & - & - & - & - & - & - \\
\hline
\textit{HuMobi} \cite{HuMobi} & Human mobility prediction & P & 3 & 0 & I & H & $\checkmark$ & $\sim$ & - & x & x & + & - \\
\hline
\textit{PTRAIL} \cite{haidri2022ptrail} & Parallelization and feature extraction & P & 4 & ** & I & H/A/O & $\checkmark$ & x & - & x & x & ++ & - \\
\hline
\textit{TransBigData} \cite{TransBigData}  & Transportation & P & 5 & 90\% & C & H & x & x & - & x & $\sim$ & - & - \\
\hline
mobilityDB \cite{mobilityDB} & Storing and querying & SQL & 6 & 97\% & I & H/A & $\sim$ & x & $\sim$ & x & x & + & - \\
\hline
Traja \cite{Traja} & Animal trajectories & P & 6 & 76\% & I & A & $\checkmark$ & $\sim$ & - & x & x & ++ & - \\
\hline
\textit{Tracktable} \cite{Tracktable} & Moving object tracking & P/C++ & 2 & ** & I & O & - & - & - & x & x & ++ & - \\
\hline
MEOS & Spatio-temporal data analysis & C++ & 4 & * & I & H/A/O & x & x & $\sim$ & x & x & + & - \\
\hline
\textit{MoveTK} \cite{movetk2020} & Computational movement analysis & C++ & - & ** & I/C & H/A/O & x & x & - & x & x & ++ & - \\
\hline
adehabitatLT \cite{adehabitatLT} & Animal habitat & R & 4 & ** & I & A & x & x & - & x & x & ++ & - \\
\hline
moveVis \cite{moveVis} & Visualization & R & 6 & 93\% & I & A & x & x & - & x & x & - & - \\
\hline
\textit{stplanr} \cite{stplanr} & Sustainable transport planning & R & 6 & * & C & H & - & x & - & x & $\checkmark$ & - & - \\
\hline
trajectories & Object tracking and interaction & R & 5 & * & I & O/H/A & x & x & - & x & x & + & - \\
\hline
trackeR \cite{trackeR} & Running and cycling data & R & 6 & 52\% & I & H & x & x & - & x & x & + & - \\
\hline
ArcGIS Pro \cite{EsriArcGISPro} & Spatial data & (P) & - & ** & I/C & O/H/A & - & - & - & x & $\checkmark$ & ++ & - \\
\hline
MobGap \cite{kirk2026mobgap} & Wearable-sensor gait/mobility digital biomarkers & (P) & - & - & I & H & - & - & - & x & x & ++ & - \\
\hline
\textbf{Fastkit-Mobility} & High-performance human mobility analysis & Rust/P & - & - & I/C & H & $\checkmark$ & $\sim$ & $\checkmark$ & $\checkmark$ & $\checkmark$ & ++ & agnostic \\

\bottomrule
\end{tabular}%
}
\label{tab:related-works-comparison}
\end{table*}