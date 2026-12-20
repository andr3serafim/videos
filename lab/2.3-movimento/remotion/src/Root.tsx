import { Composition } from "remotion";
import { NanquimEiffel } from "./NanquimEiffel";
import { ShortEiffel } from "./ShortEiffel";
import { FormigasShort } from "./FormigasShort";
import { TesteCamera } from "./TesteCamera";
import { LegendaLonga } from "./LegendaLonga";
import { GanchoLongo } from "./GanchoLongo";
import { GanchoDirecoes } from "./GanchoDirecoes";
import { VideoLongo } from "./VideoLongo";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="NanquimEiffel"
        component={NanquimEiffel}
        durationInFrames={450}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="ShortEiffel"
        component={ShortEiffel}
        durationInFrames={900}
        fps={30}
        width={1080}
        height={1920}
      />
      <Composition
        id="FormigasShort"
        component={FormigasShort}
        durationInFrames={1950}
        fps={30}
        width={1080}
        height={1920}
      />
      <Composition
        id="TesteCamera"
        component={TesteCamera}
        durationInFrames={120}
        fps={30}
        width={1080}
        height={1920}
        defaultProps={{ src: "formigas/q01.jpg" }}
      />
      <Composition
        id="LegendaLonga"
        component={LegendaLonga}
        durationInFrames={660}
        fps={30}
        width={1920}
        height={1080}
        defaultProps={{ tamanho: 50 }}
      />
      <Composition id="GanchoLongo" component={GanchoLongo} durationInFrames={180} fps={30} width={1920} height={1080} />
      <Composition id="GanchoLongoAjustado" component={GanchoLongo} durationInFrames={180} fps={30} width={1920} height={1080} defaultProps={{ ajustado: true }} />
      <Composition id="VideoLongo" component={VideoLongo} durationInFrames={14208} fps={30} width={1920} height={1080} />
      <Composition id="GanchoA" component={GanchoDirecoes} durationInFrames={180} fps={30} width={1920} height={1080} defaultProps={{ direcao: "a" as const }} />
      <Composition id="GanchoB" component={GanchoDirecoes} durationInFrames={180} fps={30} width={1920} height={1080} defaultProps={{ direcao: "b" as const }} />
      <Composition id="GanchoC" component={GanchoDirecoes} durationInFrames={180} fps={30} width={1920} height={1080} defaultProps={{ direcao: "c" as const }} />
    </>
  );
};
