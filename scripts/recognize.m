#import <Foundation/Foundation.h>
#import <Vision/Vision.h>
#import <ImageIO/ImageIO.h>

int main(void) {
    @autoreleasepool {
        NSData *data = [[NSFileHandle fileHandleWithStandardInput] readDataToEndOfFile];
        CGImageSourceRef source = CGImageSourceCreateWithData((__bridge CFDataRef)data, NULL);
        if (!source) return 1;
        CGImageRef image = CGImageSourceCreateImageAtIndex(source, 0, NULL);
        CFRelease(source);
        if (!image) return 1;
        VNRecognizeTextRequest *request = [[VNRecognizeTextRequest alloc] init];
        request.recognitionLevel = VNRequestTextRecognitionLevelAccurate;
        request.recognitionLanguages = @[@"en-US"];
        request.usesLanguageCorrection = NO;
        VNImageRequestHandler *handler = [[VNImageRequestHandler alloc] initWithCGImage:image options:@{}];
        NSError *error = nil;
        BOOL success = [handler performRequests:@[request] error:&error];
        CGImageRelease(image);
        if (!success) return 1;
        NSArray *observations = [request.results sortedArrayUsingComparator:^NSComparisonResult(VNRecognizedTextObservation *a, VNRecognizedTextObservation *b) {
            CGRect x = a.boundingBox, y = b.boundingBox;
            if (fabs(CGRectGetMidY(x)-CGRectGetMidY(y)) > MIN(x.size.height,y.size.height)*0.5)
                return CGRectGetMidY(x)>CGRectGetMidY(y) ? NSOrderedAscending : NSOrderedDescending;
            return [@(x.origin.x) compare:@(y.origin.x)];
        }];
        NSMutableArray *lines = [NSMutableArray array];
        for (VNRecognizedTextObservation *observation in observations) {
            VNRecognizedText *candidate = [observation topCandidates:1].firstObject;
            if (candidate) [lines addObject:candidate.string];
        }
        NSData *output = [NSJSONSerialization dataWithJSONObject:@{@"text":[lines componentsJoinedByString:@"\n"]} options:0 error:nil];
        if (!output) return 1;
        [[NSFileHandle fileHandleWithStandardOutput] writeData:output];
    }
    return 0;
}
