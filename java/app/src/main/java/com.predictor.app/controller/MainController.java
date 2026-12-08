package com.predictor.app.controller;


import com.predictor.app.entity.Peptide;
import com.predictor.app.entity.Peptide_Activity;
import com.predictor.app.service.StructureService;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;

@RestController
@RequestMapping("api/")
public class MainController {

    private final StructureService structureService;
    private final List<String> activePeptides = new ArrayList<>();

    public MainController(StructureService structureService) {
        this.structureService = structureService;
    }


    @PostMapping("data/upload")
    public ResponseEntity<String> uploadTable(MultipartFile file) {
        String message = "";
        try {
            switch (this.structureService.upload(file.getInputStream())) {
                case 0:
                    message = "Uploading was successful.";
                    System.out.println("Uploading was successful.");
                    return ResponseEntity.ok(message);
                case -1:
                    message = "file is empty.";
                    System.out.println(message);
                    break;
                case -2:
                    message = "Something went wrong within try";
                    System.out.println(message);
                    break;
                case -3:
                    message = "Name of the table is problematic";
                    System.out.println(message);
                    break;
                case -4:
                    message = "wrong amount of columns in the given table";
                    System.out.println(message);
                    break;
                default:
                    message = "default";

            }
        } catch (IOException exception) {
            return ResponseEntity.badRequest().body(exception.getMessage());
        }

        return ResponseEntity.badRequest().body(message);
    }


    @GetMapping("data/download/{name}")
    public ResponseEntity<byte[]> getSequences(@PathVariable("name") String name) {

        List<Peptide_Activity> list = this.structureService.getAllSequences(name);
        if (list.isEmpty()) {

            return ResponseEntity.noContent().build();
        }

        StringBuilder content = new StringBuilder();
        content.append("ID, Sequence, Activity\n");
        for (Peptide_Activity pa : list) {
            content.append(pa.getPeptide().getId()).append(", ").append(pa.getPeptide().getSequence()).append(", ").append(pa.getActivityClass()).append("\n");
        }

        byte[] contentInBytes = content.toString().getBytes(StandardCharsets.UTF_8);

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.TEXT_PLAIN);
        headers.setContentDispositionFormData("attachment", "activities_peptides.csv");


        return ResponseEntity.ok().headers(headers).contentLength(contentInBytes.length).body(contentInBytes);
    }


    @GetMapping("data/download")
    public ResponseEntity<byte[]> getActiveSequences() {

        List<Peptide> list = this.structureService.getAllActiveSequences();
        if (list.isEmpty()) {

            return ResponseEntity.noContent().build();
        }

        StringBuilder content = new StringBuilder();
        content.append("ID, Sequence\n");
        for (Peptide p : list) {
            content.append(p.getId()).append(",").append(p.getSequence()).append("\n");
        }

        byte[] contentInBytes = content.toString().getBytes(StandardCharsets.UTF_8);

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.TEXT_PLAIN);
        headers.setContentDispositionFormData("attachment", "active_peptides.csv");


        return ResponseEntity.ok().headers(headers).contentLength(contentInBytes.length).body(contentInBytes);
    }


    @DeleteMapping("data/clear")
    public ResponseEntity<Void> clearTheTables() {

        this.structureService.clearAllTheTables();
        return ResponseEntity.noContent().build();
    }


    @PostMapping("results/upload")
    public ResponseEntity<Integer> uploadResult(@RequestBody(required = false) List<String> list) {

        if (list == null || list.isEmpty()) {

            return ResponseEntity.badRequest().body(0);
        }

        this.activePeptides.clear();
        this.activePeptides.addAll(list);
        int sizeOfList = this.activePeptides.size();
        return ResponseEntity.accepted().body(sizeOfList);
    }

    @GetMapping("results")
    public ResponseEntity<List<String>> getResults() {
        if (this.activePeptides.isEmpty()) {
            return ResponseEntity.noContent().build();
        }
        return ResponseEntity.ok(this.activePeptides);
    }


}
