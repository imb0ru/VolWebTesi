<h1 align="center">
  <img src="assets/volico_text.svg" width="400" height="200" alt="VolWeb">
</h1>


# Introduction

VolWeb is a digital forensic memory analysis platform that leverages the power of the Volatility 3 framework.
It is dedicated to aiding in investigations and incident responses.

## 🧬 Objectives

The goal of VolWeb is to enhance the efficiency of memory collection and forensic analysis by providing a centralized, visual, and enhanced web application for incident responders and digital forensics investigators.
Once an investigator obtains a memory image from a Linux or Windows system (Mac coming soon), the evidence can be uploaded to VolWeb, which triggers automatic processing and extraction of artifacts using the power of the Volatility 3 framework.

Another goal is to allow users to compile technical information, such as Indicators, which can later be imported into modern CTI platforms like OpenCTI, thereby connecting your incident response and CTI teams after your investigation.

# 📘 Project Documentation and Getting Started Guide

The project documentation is available on the <a href="https://github.com/imb0ru/VolWeb/wiki/VolWeb-Documentation">Wiki</a>.
There, you will be able to deploy the tool in your investigation environment or lab.

>[!IMPORTANT]
> Take time to read the documentation in order to avoid common miss-configuration issues.

# Analysis features
A quick disclaimer: VolWeb is meant to be use in conjunction with the volatility3 framework CLI,
it offers a different way to review & investigate some of the results and will not do all of the deep dive analysis job for you.

## 🔬 Investigate

The investigate feature is one of the core feature of VolWeb.
It provides an overview of the available artefacts that were retrived by the custom volatiltiy3 engine in the backend.
If available, you can visualize the process tree and get basic information about each process, dump them etc...
You also get a enhanced view of all of the plugins results by categories.

<img width="1728" alt="image" src="assets/investigate.png">


## ፨ Explore
« _Defenders think in lists. Attackers think in graphs. As long as this is true, attackers win._ »

The explore feature comes with VolWeb 3.0 for Windows investigations (coming soon for Linux).
It enable the memory forensics expert to investigate potential suspicious processes in a graph view allowing another way to look at the data, but also correlate the volatility3 plugins to get more context.

<img width="1728" alt="image" src="https://github.com/user-attachments/assets/e77e5c07-4ff7-4bdb-9eb4-d8880e0a0107">

## 🚨 Capitalize and share STIX V2 Indicators

When the expert found malicious activies, VolWeb give you the possibility to create STIX V2 Indicators directly from the interface and centralize them in your case.
Once your case is closed, you can generate you STIX bundle and share your Indicators with your community using CTI Platforms like MISP or OpenCTI.

<img width="1728" alt="image" src="assets/indicators.png">

## 🔍 YARA Integration

VolWeb integrates YARA scanning to detect patterns and malware signatures within memory dumps. You can create rules manually, import them from `.yar` files or github repos, or paste existing rules directly into the editor. Rules can be organized into rulesets for better management and grouped scanning.

<img width="1728" alt="image" src="assets/rules.png">

The scanning interface allows flexible selection of rulesets, individual rules, or custom combinations. Results appear in a searchable grid showing memory offsets and matched content. VolWeb automatically maintains your most recent scan, allowing quick access to the last result without re-running searches.

<img width="1728" alt="image" src="assets/scan.png">

## 🪡 Interacting with the REST API

VolWeb exposes a REST API to allow analysts to interact with the platform. A swagger is available on the platform in oder to get the full documentation.
There is a dedicated repository proposing some scripts maintained by the community: https://github.com/forensicxlab/VolWeb-Scripts .

<img width="1728" alt="image" src="https://github.com/user-attachments/assets/84578c55-bba3-4695-b25e-bdb4e25c60bb">

# 🤘 Contributing

VolWeb is open to contributions. Follow the contributing guideline in the documentation to propose features.

# 🚀 Developed by
[Marco Ferrara](https://github.com/imb0ru)

# 🏢 Supported by  
[Software Engineering Laboratory, SERLAB](https://serlab.di.uniba.it/)  
[Software Engineering & Practices, SER&P](https://serandp.com/it/)
