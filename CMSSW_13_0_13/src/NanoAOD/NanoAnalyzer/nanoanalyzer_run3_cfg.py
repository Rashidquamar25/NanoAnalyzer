#!/usr/bin/env python3
"""
nanoanalyzer_run3_cfg.py - Minimal Working Configuration

This configuration includes ONLY the parameters that NanoAnalyzer actually expects.
NanoAnalyzer accesses collections via getByToken, not through parameters.

Author: Yuki (DESY)
Date: December 2024
"""

import FWCore.ParameterSet.Config as cms

process = cms.Process("NanoAnalyzer")

# ========================================================================
# Message Logger
# ========================================================================
process.load("FWCore.MessageService.MessageLogger_cfi")
process.MessageLogger.cerr.FwkReport.reportEvery = 100

# ========================================================================
# Global Tag - Run 3
# ========================================================================
process.load('Configuration.StandardSequences.FrontierConditions_GlobalTag_cff')
from Configuration.AlCa.GlobalTag import GlobalTag
process.GlobalTag = GlobalTag(process.GlobalTag, '160X_dataRun3_Prompt_v1', '')

# ========================================================================
# Geometry and Magnetic Field
# ========================================================================
process.load('Configuration.StandardSequences.GeometryRecoDB_cff')
process.load('Configuration.StandardSequences.MagneticField_cff')

# ========================================================================
# Track Building
# ========================================================================
process.load('TrackingTools.TransientTrack.TransientTrackBuilder_cfi')

# ========================================================================
# Input Source   (may be temporary, check on /pnfs)
# ========================================================================
process.source = cms.Source("PoolSource",
    fileNames = cms.untracked.vstring(
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias20/MINIAOD/PromptReco-v1/000/403/410/00000/13e69474-89b2-4143-94dd-9697b73c9a5c.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias22/MINIAOD/PromptReco-v1/000/403/346/00000/4c476986-7144-4f35-acd1-a811833f7118.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias20/MINIAOD/PromptReco-v1/000/403/420/00000/ef4b5a0d-34af-4468-9b72-90d1c950da2f.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias20/MINIAOD/PromptReco-v1/000/403/420/00000/afb5b626-9d46-4e76-bae9-50756388d72f.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias22/MINIAOD/PromptReco-v1/000/403/421/00000/ef9383dc-e638-447c-a753-e74dae7702a9.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias22/MINIAOD/PromptReco-v1/000/403/350/00000/23e55ad5-0021-4278-84c0-21c339ba5caf.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias22/MINIAOD/PromptReco-v1/000/403/346/00000/4c476986-7144-4f35-acd1-a811833f7118.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias22/MINIAOD/PromptReco-v1/000/403/421/00000/ef9383dc-e638-447c-a753-e74dae7702a9.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias22/MINIAOD/PromptReco-v1/000/403/421/00000/b68936e9-334d-4829-853f-d4a9634b85d2.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias22/MINIAOD/PromptReco-v1/000/403/421/00000/2252d225-d852-4864-b5e5-4a6773883f4f.root'
       # 'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias22/MINIAOD/PromptReco-v1/000/403/392/00000/d97ebf23-3c92-49f7-8bee-fa407487185a.root'
        'file:/pnfs/desy.de/cms/tier2/store/data/Run2026C/Special2p4TeVZeroBias22/MINIAOD/PromptReco-v1/000/403/392/00000/f8f6fbe5-24a6-4ce7-bafe-d8b7662b9ddd.root'
    )  
)

process.maxEvents = cms.untracked.PSet(
    input = cms.untracked.int32(1000000)
)

# *************************************************
# number of events to be skipped (0 by default)   *
# *************************************************
process.source.skipEvents = cms.untracked.uint32(0)


# ========================================================================
# TFileService
# ========================================================================
process.TFileService = cms.Service("TFileService",
    fileName = cms.string('NanoAOD_Run3.root'),
    closeFileFast = cms.untracked.bool(True)
)

# ========================================================================
# NanoAnalyzer - Minimal Required Configuration
# ========================================================================
process.nanoanalyzer = cms.EDAnalyzer('NanoAnalyzer',
    # These are the ONLY parameters NanoAnalyzer expects:
    outFile = cms.string('NanoAOD_Run3.root'),
    # make sure the former is the same as in the crab config, if applicable
    isData = cms.bool(True),
    hltProcess = cms.string('HLT'),
    triggerName = cms.string(''),
    nanoExtension = cms.bool(True),
    writeCovariance = cms.bool(True),
    customFlag = cms.vstring(),
)

# ========================================================================
# Path
# ========================================================================
process.p = cms.Path(process.nanoanalyzer)

# ========================================================================
# Options
# ========================================================================
process.options = cms.untracked.PSet(
    wantSummary = cms.untracked.bool(True),
)

# ========================================================================
# Print Configuration
# ========================================================================
print("=" * 80)
print("NanoAnalyzer Run 3 Configuration")
print("=" * 80)
print("Global Tag:   ", process.GlobalTag.globaltag.value())
print("Input file:   ", process.source.fileNames[0])
print("Output file:  ", process.TFileService.fileName.value())
print("Max events:   ", process.maxEvents.input.value())
print("Data/MC:      ", "Data" if process.nanoanalyzer.isData.value() else "MC")
print("NanoExt:      ", process.nanoanalyzer.nanoExtension.value())
print("=" * 80)
