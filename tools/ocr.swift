import Foundation
import Vision
import AppKit

// usage: ocr <imageDir> <outFile> [maxPages]
let args = CommandLine.arguments
guard args.count >= 3 else { print("usage: ocr <dir> <out>"); exit(1) }
let inDir = args[1]
let outFile = args[2]
let fm = FileManager.default
let exts: Set<String> = ["jpg", "jpeg", "png"]
let files = (try! fm.contentsOfDirectory(atPath: inDir)).filter { exts.contains(($0 as NSString).pathExtension.lowercased()) }.sorted()
var maxPages = files.count
if args.count >= 4, let m = Int(args[3]) { maxPages = min(m, files.count) }

let dirURL = URL(fileURLWithPath: inDir)
var texts = [String](repeating: "", count: maxPages)
let lock = NSLock()
var done = 0

DispatchQueue.concurrentPerform(iterations: maxPages) { idx in
    let f = files[idx]
    let url = dirURL.appendingPathComponent(f)
    guard let img = NSImage(contentsOf: url), let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { return }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.recognitionLanguages = ["zh-Hans", "zh-Hant", "en-US"]
    req.usesLanguageCorrection = true
    req.minimumTextHeight = 0.006
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    try? handler.perform([req])
    let obs = req.results ?? []
    // sort top-to-bottom, then left-to-right
    let sorted = obs.sorted { a, b in
        let ay = a.boundingBox.midY, by = b.boundingBox.midY
        if abs(ay - by) > 0.01 { return ay > by }
        return a.boundingBox.midX < b.boundingBox.midX
    }
    // join lines: if next line's x0 close to prev x0 and same column split, keep newline
    var lines: [(y: CGFloat, x: CGFloat, s: String)] = []
    for o in sorted {
        if let c = o.topCandidates(1).first {
            lines.append((o.boundingBox.midY, o.boundingBox.midX, c.string))
        }
    }
    // group into rows by y (within 1.2% of height) and sort by x
    var out = ""
    var curY: CGFloat = 999
    var row: [String] = []
    for l in lines {
        if abs(l.y - curY) > 0.012 && !row.isEmpty {
            out += row.joined(separator: " ") + "\n"
            row = []
        }
        row.append(l.s)
        curY = l.y
    }
    if !row.isEmpty { out += row.joined(separator: " ") + "\n" }
    texts[idx] = out
    lock.lock(); done += 1; lock.unlock()
    if done % 20 == 0 { fputs(".\(done)", stderr) }
}

var result = ""
for (i, t) in texts.enumerated() {
    result += "\n\n<!-- page \(i+1) -->\n" + t
}
try! result.write(toFile: outFile, atomically: true, encoding: .utf8)
print("\ndone \(maxPages) pages -> \(outFile) \(result.count) chars")
